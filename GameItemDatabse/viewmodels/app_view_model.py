"""
ViewModel layer.

"""
from typing import Optional, List

from models.item_types import ItemType
from models.repository import ItemRepository
from .observable import Observable


class AppViewModel:
    def __init__(self, repository: ItemRepository):
        self.repository = repository

        self.current_submenu: Optional[ItemType] = None
        self.selected_item = None
        self._search_results: Optional[List] = None  # None => not currently searching

        # Views subscribe to these instead of reading repository/globals directly
        self.on_submenu_changed = Observable()   # fires with the new ItemType (or None for main menu)
        self.on_items_changed = Observable()     # fires with no args whenever a list mutates
        self.on_selection_changed = Observable() # fires with the newly selected item (or None)
        self.on_search_changed = Observable()    # fires with results list, or None when search is cleared

    # ---------------- navigation ----------------
    def set_submenu(self, submenu: ItemType) -> None:
        self.current_submenu = submenu
        self.selected_item = None
        self._search_results = None
        self.on_submenu_changed.notify(submenu)

    def return_to_main_menu(self) -> None:
        self.current_submenu = None
        self.selected_item = None
        self._search_results = None
        self.on_submenu_changed.notify(None)

    # ---------------- reading data ----------------
    def get_current_items(self) -> List:
        """What the scroller should currently display."""
        if self._search_results is not None:
            return self._search_results
        if self.current_submenu == ItemType.WEAPON:
            return self.repository.weapons
        if self.current_submenu == ItemType.WEARABLE:
            return self.repository.wearables
        if self.current_submenu == ItemType.COLLECTIBLE:
            return self.repository.collectibles
        return []

    def is_searching(self) -> bool:
        return self._search_results is not None

    # ---------------- selection ----------------
    def select_item(self, item) -> None:
        self.selected_item = item
        self.on_selection_changed.notify(item)

    # ---------------- commands (CRUD) ----------------
    def add_item(self, item) -> None:
        self.repository.add(item)
        self.on_items_changed.notify()

    def edit_item(self, item, **field_updates) -> None:
        for key, value in field_updates.items():
            setattr(item, key, value)
        self.repository.persist_edit()
        self.on_items_changed.notify()
        self.on_selection_changed.notify(item)  # refresh the details panel too

    def delete_item(self, item) -> None:
        self.repository.remove(item)
        if self.selected_item is item:
            self.selected_item = None
            self.on_selection_changed.notify(None)
        self.on_items_changed.notify()

    # ---------------- search ----------------
    def search(self, query: str) -> int:
        query = query.strip().lower()
        if not query:
            self.clear_search()
            return 0
        results = [i for i in self.repository.all_items() if query in i.Name.lower()]
        self._search_results = results
        self.on_search_changed.notify(results)
        return len(results)

    def clear_search(self) -> None:
        self._search_results = None
        self.on_search_changed.notify(None)

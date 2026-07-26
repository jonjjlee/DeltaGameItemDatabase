import tkinter as tk

from models.item_types import ItemType
from .scroller_view import ScrollerView
from .search_view import SearchView
from .item_details_view import ItemDetailsView
from .forms import AddItemForm, EditItemForm
from .widgets import draw_quit_button


class SubmenuView:
    """One instance is (re)created each time the user switches between
    Weapons / Wearables / Collectibles, mirroring the original's
    clear_window + redraw pattern - but now every child widget gets its
    data through the ViewModel instead of a freshly-imported global list."""

    def __init__(self, window, viewmodel):
        self.window = window
        self.viewmodel = viewmodel

        for widget in window.winfo_children():
            widget.destroy()

        canvas = tk.Canvas(window, width=1300, height=500, bg="grey")
        canvas.place(x=250, y=250)

        label_frame = tk.Frame(window, bg="black")
        label_frame.pack(pady=10)
        tk.Label(label_frame, text="Delta Force", font=("Stencil", 40), bg="black", fg="green").pack(side="left")
        tk.Label(label_frame, text=" Database", font=("Stencil", 40), bg="black", fg="white").pack(side="left")

        self._nav_button("View Weapons", lambda: self._switch(ItemType.WEAPON), 15, 250)
        self._nav_button("View Gear", lambda: self._switch(ItemType.WEARABLE), 15, 330)
        self._nav_button("View Collectibles", lambda: self._switch(ItemType.COLLECTIBLE), 15, 405)
        self._nav_button("Add Item", lambda: AddItemForm(window, viewmodel), 15, 535)
        self._nav_button("Edit Item", self._edit_selected, 15, 615)
        self._nav_button("Return to Menu", self._return_to_main_menu, 15, 695)
        draw_quit_button(window, 720, 835)

        self.scroller = ScrollerView(window, viewmodel)
        self.details = ItemDetailsView(window, viewmodel)
        SearchView(window, viewmodel)

    def teardown(self):
        """Unsubscribes this screen's child views from the ViewModel.
        Must be called before switching away, since the ViewModel outlives
        every individual screen for the whole app session."""
        self.scroller.teardown()
        self.details.teardown()

    def _nav_button(self, text, command, x, y):
        tk.Button(self.window, text=text, command=command, font=("Stencil", 14),
                  fg="black", bg="lightgrey", width=18, height=2).place(x=x, y=y)

    def _switch(self, submenu: ItemType):
        self.teardown()
        self.viewmodel.set_submenu(submenu)
        SubmenuView(self.window, self.viewmodel)

    def _edit_selected(self):
        import tkinter.messagebox as messagebox
        item = self.scroller.get_selected_item()
        if item is None:
            messagebox.showwarning("Warning", "Please select an item to edit")
            return
        EditItemForm(self.window, self.viewmodel, item)

    def _return_to_main_menu(self):
        from .main_menu_view import MainMenuView
        self.teardown()
        self.viewmodel.return_to_main_menu()
        MainMenuView(self.window, self.viewmodel)
"""
Model layer replaces datamanager code with a repository pattern.
"""
import json
import os
from typing import List, Union

from .items import WeaponItem, ArmorItem, GearItem, CollectibleItem, WEARABLE_TYPES

ItemUnion = Union[WeaponItem, ArmorItem, GearItem, CollectibleItem]


class ItemRepository:
    def __init__(self, data_file: str = "itemdata.json"):
        self.data_file = data_file
        self.weapons: List[WeaponItem] = []
        self.armor: List[ArmorItem] = []
        self.gear: List[GearItem] = []
        self.collectibles: List[CollectibleItem] = []

    @property
    def wearables(self) -> List[ItemUnion]:
        return self.armor + self.gear

    def all_items(self) -> List[ItemUnion]:
        return self.weapons + self.wearables + self.collectibles

    # ---------------- persistence ----------------
    def load(self) -> bool:
        if not os.path.exists(self.data_file):
            print(f"No existing data file found at {self.data_file}. Using empty lists.")
            return False
        try:
            with open(self.data_file, "r") as f:
                data = json.load(f)
            self.weapons = [WeaponItem.from_dict(w) for w in data.get("weapons", [])]
            self.armor = [ArmorItem.from_dict(a) for a in data.get("armor", [])]
            self.gear = [GearItem.from_dict(g) for g in data.get("gear", [])]
            self.collectibles = [CollectibleItem.from_dict(c) for c in data.get("collectibles", [])]
            print(f"Data loaded successfully from {self.data_file}")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False

    def save(self) -> bool:
        try:
            data = {
                "weapons": [w.to_dict() for w in self.weapons],
                "armor": [a.to_dict() for a in self.armor],
                "gear": [g.to_dict() for g in self.gear],
                "collectibles": [c.to_dict() for c in self.collectibles],
            }
            with open(self.data_file, "w") as f:
                json.dump(data, f, indent=4)
            print(f"Data saved successfully to {self.data_file}")
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False

    # ---------------- mutation ----------------
    def add(self, item: ItemUnion) -> None:
        if isinstance(item, WeaponItem):
            self.weapons.append(item)
        elif isinstance(item, ArmorItem):
            self.armor.append(item)
        elif isinstance(item, GearItem):
            self.gear.append(item)
        elif isinstance(item, CollectibleItem):
            self.collectibles.append(item)
        else:
            raise TypeError(f"Unknown item type: {type(item)}")
        self.save()

    def remove(self, item: ItemUnion) -> None:
        for collection in (self.weapons, self.armor, self.gear, self.collectibles):
            if item in collection:
                collection.remove(item)
                break
        self.save()

    def persist_edit(self) -> None:
        """Call this after mutating attributes on an item you already hold
        a reference to (e.g. from an edit form). The object identity hasn't
        changed so nothing needs to move between lists - just re-save."""
        self.save()

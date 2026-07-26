import tkinter as tk

from models.items import WeaponItem, ArmorItem, GearItem, CollectibleItem
from .widgets import draw_size_grid, draw_item_image


class ItemDetailsView:
    def __init__(self, window, viewmodel):
        self.window = window
        self.viewmodel = viewmodel

        self.frame = tk.Frame(window, bg="green", relief=tk.SOLID, borderwidth=1)
        self.frame.place(x=572, y=522, width=980, height=225)

        left_column = tk.Frame(self.frame, bg="green")
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        right_column = tk.Frame(self.frame, bg="green")
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.left_label = tk.Label(left_column, text="", justify=tk.LEFT, font=("Stencil", 11),
                                    bg="green", anchor="nw", wraplength=350)
        self.left_label.pack(fill=tk.BOTH, expand=True)

        self.right_label = tk.Label(right_column, text="", justify=tk.CENTER, font=("Stencil", 12),
                                     bg="green", anchor="nw", wraplength=550)
        self.right_label.pack(fill=tk.BOTH, expand=True)

        self.extra_label = tk.Label(window, text="", font=("Stencil", 9), bg="grey", fg="black")
        self.extra_label.place(x=1445, y=405)

        viewmodel.on_selection_changed.subscribe(self._on_selection_changed)

    def teardown(self):
        """Must be called before this view's widgets are destroyed, or a
        dead subscriber pointing at destroyed labels stays registered on
        the ViewModel forever (it lives for the whole app session)."""
        self.viewmodel.on_selection_changed.unsubscribe(self._on_selection_changed)

    def _on_selection_changed(self, item):
        if item is None:
            self.left_label.config(text="")
            self.right_label.config(text="")
            self.extra_label.config(text="")
            return

        left_text, right_text, extra_text = self._format(item)
        draw_size_grid(self.window, item)
        draw_item_image(self.window, item, 580, 253)
        self.left_label.config(text=left_text)
        self.right_label.config(text=right_text)
        self.extra_label.config(text=extra_text)

    @staticmethod
    def _format(item):
        extra_text = f"Weight: {item.Weight} kg\n"
        right_text = f"Name:\n{item.Name}\n\nDescription: \n{item.Description}\n"

        if isinstance(item, WeaponItem):
            left_text = (
                f"Damage: {item.Damage}\n"
                f"Range: {item.Range}\n"
                f"Control: {item.Control}\n"
                f"Handling: {item.Handling}\n"
                f"Stability: {item.Stability}\n"
                f"Accuracy: {item.Accuracy}\n"
                f"Armor Penetration: {item.ArmorPenetration}\n"
                f"Fire Rate: {item.fireRate} RPM\n"
                f"Capacity: {item.capacity}\n"
                f"Mode: {item.mode}\n"
                f"Muzzle Velocity: {item.muzzlevelocity} m/s\n"
                f"Gunshot Sound: {item.gunshotsound} dB"
            )
        elif isinstance(item, ArmorItem):
            left_text = (
                f"Type: {item.WearableType}\n"
                f"Protection Level: {item.ProtectionLevel}\n"
                f"Durability: {item.Durability}\n"
                f"Protected Areas: {item.ProtectedAreas}\n"
            )
            if item.ArmorEffect:
                left_text += f"Armor Effect: {item.ArmorEffect}\n"
        elif isinstance(item, GearItem):
            left_text = f"Type: {item.WearableType}\nSlot Space: {item.Slotspace}\n\n"
            if item.GearEffect:
                left_text += f"Gear Effect: {item.GearEffect}\n"
        elif isinstance(item, CollectibleItem):
            left_text = (
                f"Type: {item.CollectibleType}\n"
                f"Source: {item.Source}\n"
                f"Rarity: {item.Rarity}\n"
            )
        else:
            left_text = ""

        return left_text, right_text, extra_text
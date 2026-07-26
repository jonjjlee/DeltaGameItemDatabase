import tkinter as tk
import tkinter.messagebox as messagebox

from models.item_types import ItemType
from models.items import WeaponItem, ArmorItem, GearItem, CollectibleItem


def _create_entry(parent, label_text, initial_value=""):
    label = tk.Label(parent, text=label_text, font=("Arial", 10), bg="grey", fg="white")
    label.pack(anchor="w", padx=5, pady=3)
    entry = tk.Entry(parent, font=("Arial", 10), width=40)
    if initial_value != "":
        entry.insert(0, str(initial_value))
    entry.pack(padx=5, pady=3)
    return entry


def _scrollable_frame(popup):
    canvas = tk.Canvas(popup, bg="grey", highlightthickness=0)
    scrollbar = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)
    frame = tk.Frame(canvas, bg="grey")
    frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    scrollbar.pack(side="right", fill="y")
    return frame


class AddItemForm:
    def __init__(self, parent_window, viewmodel):
        self.viewmodel = viewmodel
        self.submenu = viewmodel.current_submenu

        popup = tk.Toplevel(parent_window)
        popup.title("Add New Item")
        popup.geometry("800x700")
        popup.configure(bg="black")
        tk.Label(popup, text="Add New Item", font=("Stencil", 20), bg="black", fg="white").pack(pady=10)

        frame = _scrollable_frame(popup)
        self.entries = {
            "Name": _create_entry(frame, "Item Name:"),
            "Rarity": _create_entry(frame, "Rarity:"),
            "Weight": _create_entry(frame, "Weight (kg):"),
            "SizeHeight": _create_entry(frame, "Size Height:"),
            "SizeLength": _create_entry(frame, "Size Length:"),
            "Description": _create_entry(frame, "Description:"),
        }

        if self.submenu == ItemType.WEAPON:
            for field, label in [
                ("Damage", "Damage:"), ("Range", "Range:"), ("Control", "Control:"),
                ("Handling", "Handling:"), ("Stability", "Stability:"), ("Accuracy", "Accuracy:"),
                ("ArmorPenetration", "Armor Penetration:"), ("fireRate", "Fire Rate (RPM):"),
                ("capacity", "Capacity:"), ("mode", "Mode: (E.g Single, Auto, Burst)"),
                ("muzzlevelocity", "Muzzle Velocity (m/s):"), ("gunshotsound", "Gunshot Sound Distance (m):"),
            ]:
                self.entries[field] = _create_entry(frame, label)
        elif self.submenu == ItemType.WEARABLE:
            self.entries["WearableType"] = _create_entry(frame, "Type (Armor/Gear):")
            for field, label in [
                ("Durability", "Durability:"), ("ProtectionLevel", "Protection Level:"),
                ("ArmorEffect", "Armor Effect:"), ("ProtectedAreas", "Protected Areas:"),
                ("GearEffect", "Gear Effect:"), ("Slotspace", "Slot Space:"),
            ]:
                self.entries[field] = _create_entry(frame, label)
        elif self.submenu == ItemType.COLLECTIBLE:
            self.entries["CollectibleType"] = _create_entry(frame, "Collectible Type:")
            self.entries["Source"] = _create_entry(frame, "Source Location:")

        button_frame = tk.Frame(popup, bg="grey")
        button_frame.pack(pady=10, fill="x")
        tk.Button(button_frame, text="Save Item", command=lambda: self._save(popup),
                  font=("Arial", 12), bg="green", fg="white", width=15, height=2).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancel", command=popup.destroy,
                  font=("Arial", 12), bg="red", fg="white", width=15, height=2).pack(side=tk.LEFT, padx=5)

    def _save(self, popup):
        e = self.entries
        try:
            common = dict(
                Rarity=int(e["Rarity"].get()), Name=e["Name"].get(), Weight=float(e["Weight"].get()),
                SizeHeight=int(e["SizeHeight"].get()), SizeLength=int(e["SizeLength"].get()),
                Description=e["Description"].get(),
            )

            if self.submenu == ItemType.WEAPON:
                new_item = WeaponItem(
                    **common, Damage=int(e["Damage"].get()), Range=int(e["Range"].get()),
                    Control=int(e["Control"].get()), Handling=int(e["Handling"].get()),
                    Stability=int(e["Stability"].get()), Accuracy=int(e["Accuracy"].get()),
                    ArmorPenetration=int(e["ArmorPenetration"].get()), fireRate=int(e["fireRate"].get()),
                    capacity=int(e["capacity"].get()), mode=e["mode"].get(),
                    muzzlevelocity=int(e["muzzlevelocity"].get()), gunshotsound=int(e["gunshotsound"].get()),
                )
            elif self.submenu == ItemType.WEARABLE:
                wearable_type = e["WearableType"].get().strip().lower()
                if wearable_type == "armor":
                    new_item = ArmorItem(
                        **common, Durability=int(e["Durability"].get()),
                        ProtectionLevel=e["ProtectionLevel"].get(), ArmorEffect=e["ArmorEffect"].get(),
                        ProtectedAreas=e["ProtectedAreas"].get(),
                    )
                elif wearable_type == "gear":
                    new_item = GearItem(
                        **common, GearEffect=e["GearEffect"].get(), Slotspace=int(e["Slotspace"].get()),
                    )
                else:
                    messagebox.showerror("Error", "Type must be 'Armor' or 'Gear'")
                    return
            elif self.submenu == ItemType.COLLECTIBLE:
                new_item = CollectibleItem(
                    **common, CollectibleType=e["CollectibleType"].get(), Source=e["Source"].get(),
                )
            else:
                return

            self.viewmodel.add_item(new_item)
            messagebox.showinfo("Success", "Item added successfully!")
            popup.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid data types for numeric fields")
        except Exception as ex:
            messagebox.showerror("Error", f"An error occurred: {ex}")


class EditItemForm:
    def __init__(self, parent_window, viewmodel, item_to_edit):
        self.viewmodel = viewmodel
        self.item = item_to_edit
        self.submenu = viewmodel.current_submenu

        popup = tk.Toplevel(parent_window)
        popup.title("Edit Item")
        popup.geometry("900x700")
        popup.configure(bg="black")
        tk.Label(popup, text=f"Edit Item: {item_to_edit.Name}", font=("Stencil", 20),
                 bg="black", fg="white").pack(pady=10)

        frame = _scrollable_frame(popup)
        self.entries = {
            "Name": _create_entry(frame, "Item Name:", item_to_edit.Name),
            "Rarity": _create_entry(frame, "Rarity:", item_to_edit.Rarity),
            "Weight": _create_entry(frame, "Weight (kg):", item_to_edit.Weight),
            "SizeHeight": _create_entry(frame, "Size Height:", item_to_edit.SizeHeight),
            "SizeLength": _create_entry(frame, "Size Length:", item_to_edit.SizeLength),
            "Description": _create_entry(frame, "Description:", item_to_edit.Description),
        }

        if isinstance(item_to_edit, WeaponItem):
            for field, label in [
                ("Damage", "Damage:"), ("Range", "Range:"), ("Control", "Control:"),
                ("Handling", "Handling:"), ("Stability", "Stability:"), ("Accuracy", "Accuracy:"),
                ("ArmorPenetration", "Armor Penetration:"), ("fireRate", "Fire Rate (RPM):"),
                ("capacity", "Capacity:"), ("mode", "Mode:"),
                ("muzzlevelocity", "Muzzle Velocity (m/s):"), ("gunshotsound", "Gunshot Sound Distance (m):"),
            ]:
                self.entries[field] = _create_entry(frame, label, getattr(item_to_edit, field))
        elif isinstance(item_to_edit, ArmorItem):
            for field, label in [
                ("ProtectionLevel", "Protection Level:"), ("Durability", "Durability:"),
                ("ProtectedAreas", "Protected Areas:"), ("ArmorEffect", "Armor Effect:"),
            ]:
                self.entries[field] = _create_entry(frame, label, getattr(item_to_edit, field))
        elif isinstance(item_to_edit, GearItem):
            for field, label in [("Slotspace", "Slot Space:"), ("GearEffect", "Gear Effect:")]:
                self.entries[field] = _create_entry(frame, label, getattr(item_to_edit, field))
        elif isinstance(item_to_edit, CollectibleItem):
            for field, label in [("CollectibleType", "Collectible Type:"), ("Source", "Source Location:")]:
                self.entries[field] = _create_entry(frame, label, getattr(item_to_edit, field))

        button_frame = tk.Frame(popup, bg="grey")
        button_frame.pack(pady=10, fill="x")
        tk.Button(button_frame, text="Save Changes", command=lambda: self._save(popup),
                  font=("Arial", 12), bg="green", fg="black", width=15, height=2).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancel", command=popup.destroy,
                  font=("Arial", 12), bg="yellow", fg="black", width=15, height=2).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Delete Item", command=lambda: self._delete(popup),
                  font=("Arial", 12), bg="red", fg="black", width=15, height=2).pack(side=tk.LEFT, padx=5)

    def _save(self, popup):
        e = self.entries
        try:
            updates = dict(
                Name=e["Name"].get(), Rarity=int(e["Rarity"].get()), Weight=float(e["Weight"].get()),
                SizeHeight=int(e["SizeHeight"].get()), SizeLength=int(e["SizeLength"].get()),
                Description=e["Description"].get(),
            )
            if isinstance(self.item, WeaponItem):
                for field in ["Damage", "Range", "Control", "Handling", "Stability", "Accuracy",
                              "ArmorPenetration", "fireRate", "capacity", "muzzlevelocity", "gunshotsound"]:
                    updates[field] = int(e[field].get())
                updates["mode"] = e["mode"].get()
            elif isinstance(self.item, ArmorItem):
                updates["Durability"] = int(e["Durability"].get())
                updates["ProtectionLevel"] = e["ProtectionLevel"].get()
                updates["ArmorEffect"] = e["ArmorEffect"].get()
                updates["ProtectedAreas"] = e["ProtectedAreas"].get()
            elif isinstance(self.item, GearItem):
                updates["Slotspace"] = int(e["Slotspace"].get())
                updates["GearEffect"] = e["GearEffect"].get()
            elif isinstance(self.item, CollectibleItem):
                updates["CollectibleType"] = e["CollectibleType"].get()
                updates["Source"] = e["Source"].get()

            # This is fix #1 from before, now structurally guaranteed by the
            # ViewModel: persist_edit() only ever runs as part of edit_item(),
            # which only runs when Save Changes is actually clicked.
            self.viewmodel.edit_item(self.item, **updates)
            messagebox.showinfo("Success", "Item updated successfully!")
            popup.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid data types for numeric fields")
        except Exception as ex:
            messagebox.showerror("Error", f"An error occurred: {ex}")

    def _delete(self, popup):
        self.viewmodel.delete_item(self.item)
        popup.destroy()

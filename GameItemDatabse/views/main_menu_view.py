import tkinter as tk
from PIL import Image, ImageTk

from models.item_types import ItemType
from .widgets import draw_quit_button


class MainMenuView:
    def __init__(self, window, viewmodel):
        self.window = window
        self.viewmodel = viewmodel

        for widget in window.winfo_children():
            widget.destroy()

        self._draw_title()
        tk.Canvas(window, width=955, height=500, bg="grey").place(x=300, y=250)

        self._panel("IMG/Weapon.png", 315, "View Weapons", lambda: self._open(ItemType.WEAPON), 355)
        self._panel("IMG/Gear.png", 630, "View Gear", lambda: self._open(ItemType.WEARABLE), 670)
        self._panel("IMG/Item.png", 945, "View Collectibles", lambda: self._open(ItemType.COLLECTIBLE), 975)

        draw_quit_button(window, 720, 835)

    def _draw_title(self):
        label_frame = tk.Frame(self.window, bg="black")
        label_frame.pack(pady=125)
        tk.Label(label_frame, text="Welcome to ", font=("Stencil", 40), bg="black", fg="white").pack(side="left")
        tk.Label(label_frame, text="Delta Force", font=("Stencil", 40), bg="black", fg="green").pack(side="left")
        tk.Label(label_frame, text=" Database", font=("Stencil", 40), bg="black", fg="white").pack(side="left")
        tk.Label(self.window, text="CONFIDENTIAL INFORMATION FOR ELITE OPERATOR ONLY",
                 font=("Stencil", 15), bg="black", fg="white").place(x=500, y=200)

    def _panel(self, image_path, x, button_text, command, button_x):
        try:
            image = Image.open(image_path).resize((300, 460), Image.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            image_label = tk.Label(self.window, image=photo, bg="black")
            image_label.image = photo
            image_label.place(x=x, y=270)
        except FileNotFoundError:
            tk.Label(self.window, text="NO IMAGE", bg="black", fg="pink").place(x=x, y=270, width=300, height=460)

        tk.Button(self.window, text=button_text, command=command, font=("Stencil", 14),
                  fg="black", bg="lightgrey", width=18, height=2).place(x=button_x, y=670)

    def _open(self, submenu: ItemType):
        from .submenu_view import SubmenuView
        self.viewmodel.set_submenu(submenu)
        SubmenuView(self.window, self.viewmodel)

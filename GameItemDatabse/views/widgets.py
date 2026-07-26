"""
View layer: small reusable drawing helpers.

"""
import tkinter as tk
from PIL import Image, ImageTk

from models.items import ArmorItem, GearItem


def display_name(item) -> str:
    """Same formatting the old scroller used: wearables get a [Type] prefix."""
    if isinstance(item, (ArmorItem, GearItem)):
        return f"[{item.WearableType}] {item.Name}"
    return item.Name


def draw_quit_button(window, x, y):
    button = tk.Button(window, text="Quit", command=window.quit,
                        font=("Arial", 14), fg="red", bg="black", width=12, height=2)
    button.place(x=x, y=y)
    return button


def draw_size_grid(window, item):
    grid_size = 6
    cell_size = 15
    grid_canvas = tk.Canvas(window, width=grid_size * cell_size, height=grid_size * cell_size,
                             bg="black", highlightthickness=2, highlightbackground="white")
    grid_canvas.place(x=1450, y=425)

    item_height = min(item.SizeHeight, grid_size)
    item_length = min(item.SizeLength, grid_size)

    for row in range(grid_size):
        for col in range(grid_size):
            x1, y1 = col * cell_size, row * cell_size
            x2, y2 = x1 + cell_size, y1 + cell_size
            if row < item_height and col < item_length:
                fill_color, outline_color = "white", "grey"
            else:
                fill_color, outline_color = "grey", "black"
            grid_canvas.create_rectangle(x1, y1, x2, y2, fill=fill_color, outline=outline_color, width=1)

    label = tk.Label(window, text="Size:\n", bg="grey", fg="black", font=("Stencil", 10), anchor="center")
    label.place(x=1410, y=420)
    return grid_canvas, label


def draw_item_image(window, item, x, y):
    for widget in window.winfo_children():
        if getattr(widget, "name", None) == "item_image_label":
            widget.destroy()

    try:
        cleaned_name = item.Name.replace(" ", "_").replace("-", "_").upper()
        image_path = f"IMG/{cleaned_name}.png"
        image = Image.open(image_path)
        image = image.resize((700, 250), Image.LANCZOS)
        photo = ImageTk.PhotoImage(image)
        image_label = tk.Label(window, image=photo, bg="grey", relief=tk.SOLID, borderwidth=2)
        image_label.image = photo  # prevent garbage collection
        image_label.name = "item_image_label"
        image_label.place(x=x, y=y)
    except FileNotFoundError:
        placeholder = tk.Label(window, text="NO IMAGE AVAILABLE", font=("Stencil", 20),
                                bg="black", fg="pink", relief=tk.SOLID, borderwidth=2)
        placeholder.name = "item_image_label"
        placeholder.place(x=x, y=y, width=700, height=250)
    except Exception:
        error_label = tk.Label(window, text="Some other error occurred loading the image.",
                                font=("Stencil", 10))
        error_label.name = "item_image_label"
        error_label.place(x=x, y=y, width=700, height=250)

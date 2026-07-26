"""
replacing window.py
"""
import tkinter as tk

from models.repository import ItemRepository
from viewmodels.app_view_model import AppViewModel
from views.main_menu_view import MainMenuView


def main():
    repository = ItemRepository(data_file="itemdata.json")
    repository.load()

    viewmodel = AppViewModel(repository)

    window = tk.Tk()
    window.title("Delta Force DataBase")
    window.geometry("1600x900")
    window.configure(bg="black")

    MainMenuView(window, viewmodel)
    window.mainloop()


if __name__ == "__main__":
    main()

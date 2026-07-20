import tkinter as tk
from Draw_UI import draw_main_menu, draw_quit_button, draw_main_menu_final, draw_main_menu_text
from DataManager import load_all_data

def Open_Mainwindow():
    # Load data from JSON file (or use defaults if file doesn't exist)
    load_all_data()
    
    window = tk.Tk()
    window.title("Delta Force DataBase")
    window.geometry("1600x900")
    window.configure(bg="black")
    draw_main_menu_text(window)
    draw_main_menu(window)
    draw_quit_button(window, 720, 835)
    draw_main_menu_final(window)
    window.mainloop()

Open_Mainwindow()
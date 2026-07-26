import tkinter as tk
import tkinter.messagebox as messagebox


class SearchView:
    def __init__(self, window, viewmodel):
        self.viewmodel = viewmodel

        label = tk.Label(window, text="Key in an item name below to search", bg="black", fg="white")
        label.place(x=1358, y=225)

        self.entry = tk.Entry(window, width=23, font=("Stencil", 12))
        self.entry.place(x=1300, y=252)

        search_button = tk.Button(window, text="🔍", font=("Arial", 12), command=self._on_search)
        search_button.place(x=1515, y=252)

        clear_button = tk.Button(window, text="Clear", font=("Arial", 10), command=self._on_clear)
        clear_button.place(x=1515, y=280)

    def _on_search(self):
        query = self.entry.get()
        if not query.strip():
            messagebox.showwarning("Search", "Please enter a search term")
            return
        count = self.viewmodel.search(query)
        if count > 0:
            messagebox.showinfo("Search", f"Found {count} result(s) across all categories")
        else:
            messagebox.showinfo("Search", "No items found matching your search")
            self.viewmodel.clear_search()

    def _on_clear(self):
        self.entry.delete(0, tk.END)
        self.viewmodel.clear_search()

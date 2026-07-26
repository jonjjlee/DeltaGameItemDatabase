import tkinter as tk

from .widgets import display_name


class ScrollerView:
    def __init__(self, window, viewmodel):
        self.window = window
        self.viewmodel = viewmodel

        frame = tk.Frame(window)
        frame.place(x=250, y=250)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, width=27, height=20,
                                   font=("Stencil", 15))
        self.listbox.pack(side=tk.LEFT)
        scrollbar.config(command=self.listbox.yview)

        self.listbox.bind("<<ListboxSelect>>", self._on_select)

        # React to the ViewModel instead of being told to refresh manually
        self._on_search_changed_handler = lambda _results: self._refresh()
        viewmodel.on_items_changed.subscribe(self._refresh)
        viewmodel.on_search_changed.subscribe(self._on_search_changed_handler)

        self._refresh()

    def teardown(self):
        """Must be called before this view's widgets are destroyed, or a
        dead subscriber pointing at a destroyed listbox stays registered
        on the ViewModel forever (it lives for the whole app session)."""
        self.viewmodel.on_items_changed.unsubscribe(self._refresh)
        self.viewmodel.on_search_changed.unsubscribe(self._on_search_changed_handler)

    def _refresh(self):
        self.listbox.delete(0, tk.END)
        for item in self.viewmodel.get_current_items():
            self.listbox.insert(tk.END, display_name(item))

    def _on_select(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return
        items = self.viewmodel.get_current_items()
        self.viewmodel.select_item(items[selection[0]])

    def get_selected_item(self):
        selection = self.listbox.curselection()
        items = self.viewmodel.get_current_items()
        if selection and selection[0] < len(items):
            return items[selection[0]]
        return None
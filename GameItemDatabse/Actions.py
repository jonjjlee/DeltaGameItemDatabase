import tkinter as tk  
from Itemdata import ItemType
#Actions file to keep general function that are not related to drawing new labels
#------------------------------list of functions----------------------------------------
#
# get_current_submenu 
#
# set_current_submenu
#
# clear_window (simple clear window function to destroy all widget)
#
# Reopen_Mainwindow (function to reopen the submenu from the return menu)
#
# QUIT? (function to quit the program)
#
# delete_item (function to delete the selected item, refreshes page after)
#
# add_item(function to add item to the current submenu list, refreshes the page after)
#
# edit_selected_item (function to edit the currently selected item on the scroller)
# open_weapon_submenu (opens submenu window with weapon data)
#
# open_gear(wearable)_submenu (opens submenu window with wearable data)
#
# open_collectible_sub_menu (opens submenu window with wearable data)
#
# search_items (opens submenu window with wearable data)
#
# clear_search (function to be used on the clear search button)
#
# setup_search_selection (does the intial setup for show detail selection for the searchh results)


#setting variable to keep track of which submenu we are in
global current_submenu
current_submenu = None

#getter and setter for current submenu
def get_current_submenu():
    global current_submenu
    return current_submenu
def set_current_submenu(submenu):
    global current_submenu
    current_submenu = submenu

#Function to clear the window
def clear_window(window):
    for widget in window.winfo_children():
        widget.destroy()

#Function to reopen main menu
def Reopen_Mainwindow(window):
    from Draw_UI import draw_main_menu,draw_main_menu_text, draw_quit_button, draw_main_menu_final
    clear_window(window)
    draw_main_menu_text(window)
    # Calls the draw functions from Draw.py
    draw_main_menu(window)
    draw_quit_button(window, 700, 835)
    #Draws the final main menu with images and buttons
    draw_main_menu_final(window)
    window.mainloop()

#QUIT?
def quit_option():
    quit()

#Delete item function
def delete_item(item_to_delete, popup, window):
    from Draw_UI import draw_sub_menu
    from Itemdata import weapon_list, wearable_list, collectible_list
    if item_to_delete in weapon_list:
        weapon_list.remove(item_to_delete)
    elif item_to_delete in wearable_list:
        wearable_list.remove(item_to_delete)
    elif item_to_delete in collectible_list:
        collectible_list.remove(item_to_delete)
    popup.destroy()
    # Refresh the parent window to reflect the deletion
    from Draw_UI import draw_scroller
    clear_window(window)
    draw_sub_menu(window)
    draw_scroller(window)
    from DataManager import save_all_data
    save_all_data()  # Save after deleting item

#Function to add items
def add_item(prompt):
    userinput = input(prompt)
    if userinput == "Weapon":
        # Add weapon logic here
        pass
    elif userinput == "Gear":
        return
    elif userinput == "Collectible":
        pass

#Function to edit item (based on currently selected item in the scroller listbox)
def edit_selected_item(window, listbox):
    from Draw_UI import draw_edit_form
    selected_index = listbox.curselection()
    if selected_index:
        from Actions import get_current_submenu
        from Itemdata import ItemType, weapon_list, wearable_list, collectible_list
        
        current_submenu = get_current_submenu()
        item_to_edit = None
        
        if current_submenu == ItemType.WEAPON:
            item_to_edit = weapon_list[selected_index[0]]
        elif current_submenu == ItemType.WEARABLE:
            item_to_edit = wearable_list[selected_index[0]]
        elif current_submenu == ItemType.COLLECTIBLE:
            item_to_edit = collectible_list[selected_index[0]]
        
        if item_to_edit:
            draw_edit_form(window, item_to_edit)
    else:
        import tkinter.messagebox as messagebox
        messagebox.showwarning("Warning", "Please select an item to edit")

#Function to open weapon submenu
def open_weapon_submenu(window):
    from Draw_UI import draw_sub_menu, draw_scroller, draw_quit_button
    clear_window(window)
    # Add code to draw weapon submenu here
    draw_sub_menu(window)
    #CODE TO MAKE SURE THE SCROLLER ROTATES TO USE THE CORRECT DATALLIST
    set_current_submenu(ItemType.WEAPON) 
    draw_quit_button(window, 720, 835)
    draw_scroller(window)

#function to open gear(wearable) submenu
def open_gear_submenu(window):
    from Draw_UI import draw_sub_menu, draw_scroller, draw_quit_button, draw_main_menu_option
    from Itemdata import wearable_list
    clear_window(window)
    # Add code to draw gear submenu here
    draw_sub_menu(window)
    #CODE TO MAKE SURE THE SCROLLER ROTATES TO USE THE CORRECT DATALLIST
    set_current_submenu(ItemType.WEARABLE) 
    draw_quit_button(window, 720, 835)
    draw_scroller(window)

#Function to open collectibles submenu
def open_collectibles_submenu(window):
    from Draw_UI import draw_sub_menu, draw_scroller, draw_quit_button
    clear_window(window)
    # Add code to draw collectibles submenu here
    draw_sub_menu(window)
    #CODE TO MAKE SURE THE SCROLLER ROTATES TO USE THE CORRECT DATALLIST
    set_current_submenu(ItemType.COLLECTIBLE)
    draw_quit_button(window, 720, 835)
    draw_scroller(window)

#Function to search items across ALL lists
def search_items(window, search_entry, listbox):
    from Itemdata import ItemType, weapon_list, wearable_list, collectible_list
    import tkinter.messagebox as messagebox
    
    query = search_entry.get().strip().lower()
    
    if not query:
        messagebox.showwarning("Search", "Please enter a search term")
        return
    
    # Search across ALL item lists
    weapon_results = [weapon for weapon in weapon_list if query in weapon.Name.lower()]
    wearable_results = [item for item in wearable_list if query in item.Name.lower()]
    collectible_results = [collectible for collectible in collectible_list if query in collectible.Name.lower()]
    
    # Clear listbox
    listbox.delete(0, tk.END)
    
    total_results = len(weapon_results) + len(wearable_results) + len(collectible_results)
    
    if total_results > 0:
        # Add weapons
        for weapon in weapon_results:
            listbox.insert(tk.END, weapon.Name)
        
        # Add wearables
        for item in wearable_results:
            listbox.insert(tk.END, f"[{item.WearableType}] {item.Name}")
        
        # Add collectibles
        for collectible in collectible_results:
            listbox.insert(tk.END, collectible.Name)
        
        messagebox.showinfo("Search", f"Found {total_results} result(s) across all categories")
    else:
        messagebox.showinfo("Search", "No items found matching your search")
        # Restore full lists
        for weapon in weapon_list:
            listbox.insert(tk.END, weapon.Name)
        for item in wearable_list:
            listbox.insert(tk.END, f"[{item.WearableType}] {item.Name}")
        for collectible in collectible_list:
            listbox.insert(tk.END, collectible.Name)

#Function to clear the search results from the listbox
def clear_search(search_entry, window, listbox):
    search_entry.delete(0, tk.END)
    from Itemdata import ItemType, weapon_list, wearable_list, collectible_list
    
    current_submenu = get_current_submenu()
    listbox.delete(0, tk.END)
    
    if current_submenu == ItemType.WEAPON:
        for weapon in weapon_list:
            listbox.insert(tk.END, weapon.Name)
    elif current_submenu == ItemType.WEARABLE:
        for item in wearable_list:
            listbox.insert(tk.END, f"[{item.WearableType}] {item.Name}")
    elif current_submenu == ItemType.COLLECTIBLE:
        for collectible in collectible_list:
            listbox.insert(tk.END, collectible.Name)

#Function to setup for detail selection and display from search results
def setup_search_selection(window, listbox):
    from Itemdata import weapon_list, wearable_list, collectible_list
    
    def on_search_select(event):
        selected_index = listbox.curselection()
        if selected_index:
            selected_text = listbox.get(selected_index[0])
            selected_item = None
            
            # Search in weapons
            for weapon in weapon_list:
                if weapon.Name == selected_text:
                    selected_item = weapon
                    break
            
            # Search in wearables
            if not selected_item:
                for item in wearable_list:
                    if f"[{item.WearableType}] {item.Name}" == selected_text or item.Name == selected_text:
                        selected_item = item
                        break
            
            # Search in collectibles
            if not selected_item:
                for collectible in collectible_list:
                    if collectible.Name == selected_text:
                        selected_item = collectible
                        break
            
            # Display item details if found
            if selected_item:
                # Import here to avoid circular imports
                from Draw_UI import draw_search_item_details
                draw_search_item_details(window, selected_item)
    
    # Remove old binding if it exists
    try:
        listbox.unbind("<<ListboxSelect>>")
    except:
        pass
    
    listbox.bind("<<ListboxSelect>>", on_search_select)
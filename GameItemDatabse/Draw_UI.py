import tkinter as tk
from PIL import Image, ImageTk
from Actions import open_weapon_submenu, open_gear_submenu, open_collectibles_submenu
from Itemdata import weapon_list, wearable_list, collectible_list

#this file is getting too big, consider breaking up into additional smaller files to draw for different submenus etc.....

#------------------------------------------------------------------------CONTENTS MENU------------------------------
#draw_main_menu_text (Draws the specific text in the main menu position)
# 
#draw_size_grid (Draws the 6x6 grid to show the item size in a inventory, is used in DRAW_ITEM_DETAILS at ON_SELECT)
#
#draw_searchbar (draws the search bar, enter and clear button)
#
#draw_input_form (creates the additional popup window with all the dependencies needed to recieve user input to create a new item, input validation is inside i think? i added)
#       It contains CREATE_ENTRY & CREATE_DROPDOWN(!!!!!!!!!!!!!TO DO) For further user input optimization
#       Also contains SAVE_ITEM to save and update the original listbox scroller and data lists with the new item
#       At the bottom contains code to create the save and cancel button for the popup window also
#
#draw_edit_form (creates popup window with all dependencies to edit the currently selected item in the submenu scroller)(works with edit_selected_item in ACTIONS)
#       Contains CREATE_ENTRY again if u don't know what this is for why didn't u read above....
#       Also contains SAVE_CHANGES to save the changes made to the selected item and update the original listbox scroller and data lists .
#       Also has a delete button to delete and item
#
#draw_scroller (creates the main itemlist scroller in all the submenus is configured to swap itemlists based on the submenu that is selected)
#       !! Drawing of edit button is also relegated here as it depends on the scroller listbox for item edit selection
#
#draw_item_details (Takes addtion fields from the itemlist object and displays it on the screen in a format based on which item is selected on the scroller listbox)
#       ON_SELECT helps with this to detect selection
#       It then selects the specific item data list based on the ENUM ItemType
#
#draw_item_img (after searching for corresponding item name in img folder)
#
#draw_main_menu(Draws specifically the canvas so i can put images and buttons)
#
#draw_main_menu_option(Draws the buttons reusable and is used for all options in the menu and submenu EXCLUDING EDIT for reasone explained above)
#
#draw_sub_menu(Draws the base submenu that all 3 item subtypes use)
#
#draw_main_menu_final (Adds in the final touches for images and buttons for the main menu)
#
#draw_quit_button (Creation of Quit button for reusability, possible clash with clear_menu?)
#
#draw_search_item_details(Similar to draw item details but made for search item functionality)

#DRAW SIZE GRID (POTENTIAL CHANGE SIZE OF GRID BASED ON SUBMENU e.g weapon = 7x4, gear 4x4, item, 4x4)
def draw_main_menu_text(window):
    label_frame = tk.Frame(window, bg="black")
    label_frame.pack(pady=125)
    # First part of the text 'Welcome to'
    label1 = tk.Label(label_frame, text="Welcome to ", font=("Stencil", 40), bg="black", fg="white")
    label1.pack(side="left")
    # "Delta Force" in green
    label2 = tk.Label(label_frame, text="Delta Force", font=("Stencil", 40), bg="black", fg="green")
    label2.pack(side="left")
    # Last part of the text 'Database'
    label3 = tk.Label(label_frame, text=" Database", font=("Stencil", 40), bg="black", fg="white")
    label3.pack(side="left")
    # Second line of text
    second_line = tk.Label(window, text="CONFIDENTIAL INFORMATION FOR ELITE OPERATOR ONLY", font=("Stencil", 15), bg="black", fg="white")
    second_line.place(x=500, y=200)


def draw_size_grid(window, item):
    # Grid dimensions
    grid_size = 6
    cell_size = 15
    grid_width = 6 * cell_size
    grid_height = grid_size * cell_size
    
    # Create a canvas for the grid
    grid_canvas = tk.Canvas(window, width=grid_width, height=grid_height, 
                           bg="black", highlightthickness=2, highlightbackground="white")
    grid_canvas.place(x=1450, y=425)
    
    # Get item dimensions (ensure they don't exceed grid size)
    item_height = min(item.SizeHeight, grid_size)
    item_length = min(item.SizeLength, grid_size)
    
    # Draw the grid
    for row in range(grid_size):
        for col in range(grid_size):
            x1 = col * cell_size
            y1 = row * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            
            # Check if this cell should be highlighted
            # Highlight if within the item's dimensions (top-left corner)
            if row < item_height and col < item_length:
                fill_color = "white"
                outline_color = "grey"
            else:
                fill_color = "grey"
                outline_color = "black"
            
            # Draw the rectangle
            grid_canvas.create_rectangle(x1, y1, x2, y2, fill=fill_color, outline=outline_color, width=1)
    
    # Add label showing dimensions
    label = tk.Label(window, text="Size:\n", bg="grey", fg ="black", font= ("Stencil", 10), anchor = "center")
    label.place(x=1410, y=420)

#Adds a searchbar to search for items
def draw_searchbar(window, listbox):
    from Actions import clear_search, search_items, setup_search_selection
    # Create a label
    label = tk.Label(window, text="Key in an item name below to search", bg="black", fg="white")
    label.place(x=1358, y=225)

    # Create an entry widget (search bar)
    search_entry = tk.Entry(window, width=23, font=("Stencil", 12))
    search_entry.place(x=1300, y=252)

    # Create a search button
    search_button = tk.Button(window, text="🔍", font=("Arial", 12), 
                             command=lambda: search_items(window, search_entry, listbox))
    search_button.place(x=1515, y=252)
    
    # Create a clear button
    clear_button = tk.Button(window, text="Clear", font=("Arial", 10),
                            command=lambda: clear_search(search_entry, window, listbox))
    clear_button.place(x=1515, y=280)
    
    # Setup selection binding for search results
    setup_search_selection(window, listbox)

#Function to draw the input form for adding items
def draw_input_form(parent_window):
    from Actions import get_current_submenu
    from Itemdata import ItemType, WeaponItem, ArmorItem, GearItem, CollectibleItem, weapon_list, armor_list, gear_list, collectible_list
    import tkinter.messagebox as messagebox
    
    current_submenu = get_current_submenu()
    
    # Create popup window
    popup = tk.Toplevel(parent_window)
    popup.title("Add New Item")
    popup.geometry("800x700")
    popup.configure(bg="Black")
    
    # Title
    title_label = tk.Label(popup, text="Add New Item", font=("Stencil", 20),bg = "black", fg="white")
    title_label.pack(pady=10)
    
    # Create scrollable frame
    canvas = tk.Canvas(popup, bg="grey", highlightthickness=0)
    scrollbar = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="grey")
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    scrollbar.pack(side="right", fill="y")
    
    # List to store entry widgets
    entries = {}
    #God can also help me that would be great
    # Helper function to create label-entry pairs
    def create_entry(parent, label_text):
        label = tk.Label(parent, text=label_text, font=("Arial", 10), bg="grey", fg="white")
        label.pack(anchor="w", padx=5, pady=3)
        entry = tk.Entry(parent, font=("Arial", 10), width=40)
        entry.pack(padx=5, pady=3)
        return entry
    #Helper function to create drop down menus if prefered
    def create_dropdown(parent, label_text, options):
        label = tk.Label(parent, text=label_text, font=("Arial", 10), bg="grey", fg="white")
        label.pack(anchor="w", padx=5, pady=3)
        
        dropdown = tk.OptionMenu(parent, tk.StringVar(value=options[0]), *options)
        dropdown.config(font=("Arial", 10), width=37, bg="white", fg="black")
        dropdown.pack(padx=5, pady=3)
        return dropdown
    # Common fields for all items
    entries['Name'] = create_entry(scrollable_frame, "Item Name:")
    entries['Rarity'] = create_entry(scrollable_frame, "Rarity:")
    entries['Weight'] = create_entry(scrollable_frame, "Weight (kg):")
    entries['SizeHeight'] = create_entry(scrollable_frame, "Size Height:")
    entries['SizeLength'] = create_entry(scrollable_frame, "Size Length:")
    entries['Description'] = create_entry(scrollable_frame, "Description:")
    
    # Item-specific fields
    if current_submenu == ItemType.WEAPON:
        entries['Damage'] = create_entry(scrollable_frame, "Damage:")
        entries['Range'] = create_entry(scrollable_frame, "Range:")
        entries['Control'] = create_entry(scrollable_frame, "Control:")
        entries['Handling'] = create_entry(scrollable_frame, "Handling:")
        entries['Stability'] = create_entry(scrollable_frame, "Stability:")
        entries['Accuracy'] = create_entry(scrollable_frame, "Accuracy:")
        entries['ArmorPenetration'] = create_entry(scrollable_frame, "Armor Penetration:")
        entries['fireRate'] = create_entry(scrollable_frame, "Fire Rate (RPM):")
        entries['capacity'] = create_entry(scrollable_frame, "Capacity:")
        entries['mode'] = create_entry(scrollable_frame, "Mode: (E.g Single, Auto, Burst)")
        entries['muzzlevelocity'] = create_entry(scrollable_frame, "Muzzle Velocity (m/s):")
        entries['gunshotsound'] = create_entry(scrollable_frame, "Gunshot Sound Distance (m)):")
        #why did i decide to combine wearables
    elif current_submenu == ItemType.WEARABLE:
        entries['WearableType'] = create_entry(scrollable_frame, "Type (Armor/Gear):")
        entries['Durability'] = create_entry(scrollable_frame, "Durability:")
        entries['ProtectionLevel'] = create_entry(scrollable_frame, "Protection Level:")
        entries['ArmorEffect'] = create_entry(scrollable_frame, "Armor Effect:")
        entries['ProtectedAreas'] = create_entry(scrollable_frame, "Protected Areas:")
        entries['GearEffect'] = create_entry(scrollable_frame, "Gear Effect:")
        entries['Slotspace'] = create_entry(scrollable_frame, "Slot Space:")
        
    elif current_submenu == ItemType.COLLECTIBLE:
        entries['CollectibleType'] = create_entry(scrollable_frame, "Collectible Type:")
        entries['Source'] = create_entry(scrollable_frame, "Source Location:")
    
    # Save function
    # Save function (i think i'm losing it)
    def save_item():
        try:
            if current_submenu == ItemType.WEAPON:
                new_weapon = WeaponItem(
                    Rarity=int(entries['Rarity'].get()),
                    Name=entries['Name'].get(),
                    Weight=float(entries['Weight'].get()),
                    SizeHeight=int(entries['SizeHeight'].get()),
                    SizeLength=int(entries['SizeLength'].get()),
                    Description=entries['Description'].get(),
                    Damage=int(entries['Damage'].get()),
                    Range=int(entries['Range'].get()),
                    Control=int(entries['Control'].get()),
                    Handling=int(entries['Handling'].get()),
                    Stability=int(entries['Stability'].get()),
                    Accuracy=int(entries['Accuracy'].get()),
                    ArmorPenetration=int(entries['ArmorPenetration'].get()),
                    fireRate=int(entries['fireRate'].get()),
                    capacity=int(entries['capacity'].get()),
                    mode=entries['mode'].get(),
                    muzzlevelocity=int(entries['muzzlevelocity'].get()),
                    gunshotsound=int(entries['gunshotsound'].get())
                )
                weapon_list.append(new_weapon)
                
            elif current_submenu == ItemType.WEARABLE:
                wearable_type = entries['WearableType'].get().lower()
                
                if wearable_type == "armor":
                    new_armor = ArmorItem(
                        Rarity=int(entries['Rarity'].get()),
                        Name=entries['Name'].get(),
                        Weight=float(entries['Weight'].get()),
                        SizeHeight=int(entries['SizeHeight'].get()),
                        SizeLength=int(entries['SizeLength'].get()),
                        Description=entries['Description'].get(),
                        Durability=int(entries['Durability'].get()),
                        ProtectionLevel=entries['ProtectionLevel'].get(),
                        ArmorEffect=entries['ArmorEffect'].get(),
                        ProtectedAreas=entries['ProtectedAreas'].get()
                    )
                    armor_list.append(new_armor)
                    # Update wearable_list to include the new armor
                    wearable_list.append(new_armor)
                    
                elif wearable_type == "gear":
                    new_gear = GearItem(
                        Rarity=int(entries['Rarity'].get()),
                        Name=entries['Name'].get(),
                        Weight=float(entries['Weight'].get()),
                        SizeHeight=int(entries['SizeHeight'].get()),
                        SizeLength=int(entries['SizeLength'].get()),
                        Description=entries['Description'].get(),
                        GearEffect=entries['GearEffect'].get(),
                        Slotspace=int(entries['Slotspace'].get())
                    )
                    gear_list.append(new_gear)
                    # Update wearable_list to include the new gear
                    wearable_list.append(new_gear)
                    #future jon hates old jons ideas
            elif current_submenu == ItemType.COLLECTIBLE:
                new_collectible = CollectibleItem(
                    Rarity=int(entries['Rarity'].get()),
                    Name=entries['Name'].get(),
                    Weight=float(entries['Weight'].get()),
                    SizeHeight=int(entries['SizeHeight'].get()),
                    SizeLength=int(entries['SizeLength'].get()),
                    Description=entries['Description'].get(),
                    CollectibleType=entries['CollectibleType'].get(),
                    Source=entries['Source'].get()
                )
                collectible_list.append(new_collectible)
            
            # Show success message
            messagebox.showinfo("Success", "Item added successfully!")
            popup.destroy()
            
            # Refresh the submenu to show the new item
            if current_submenu == ItemType.WEAPON:
                open_weapon_submenu(parent_window)
            elif current_submenu == ItemType.WEARABLE:
                open_gear_submenu(parent_window)
            elif current_submenu == ItemType.COLLECTIBLE:
                open_collectibles_submenu(parent_window)
                
        except ValueError:
            messagebox.showerror("Error", "Please enter valid data types for numeric fields")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

        from DataManager import save_all_data
        save_all_data()  # Save after adding new item
    
    # Button frame at bottom
    button_frame = tk.Frame(popup, bg="grey")
    button_frame.pack(pady=10, fill="x")
    
    # Save button
    save_button = tk.Button(button_frame, text="Save Item", command=save_item, 
                           font=("Arial", 12), bg="green", fg="white", width=15, height=2)
    save_button.pack(side=tk.LEFT, padx=5)
    
    # Cancel button
    cancel_button = tk.Button(button_frame, text="Cancel", command=popup.destroy, 
                             font=("Arial", 12), bg="red", fg="white", width=15, height=2)
    cancel_button.pack(side=tk.LEFT, padx=5)

#Function to create the form to allow users to edit an item
def draw_edit_form(parent_window, item_to_edit):
    from Actions import get_current_submenu, open_weapon_submenu, open_gear_submenu, open_collectibles_submenu
    from Itemdata import ItemType, weapon_list, armor_list, gear_list, collectible_list, wearable_list
    import tkinter.messagebox as messagebox
    
    current_submenu = get_current_submenu()
    
    # Create popup window
    popup = tk.Toplevel(parent_window)
    popup.title("Edit Item")
    popup.geometry("900x700")
    popup.configure(bg="Black")
    
    # Title
    title_label = tk.Label(popup, text=f"Edit Item: {item_to_edit.Name}", font=("Stencil", 20), bg="black", fg="white")
    title_label.pack(pady=10)
    
    # Create scrollable frame
    canvas = tk.Canvas(popup, bg="grey", highlightthickness=0)
    scrollbar = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="grey")
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    scrollbar.pack(side="right", fill="y")
    
    # Dictionary to store entry widgets
    entries = {}
    
    # Helper function to create label-entry pairs
    def create_entry(parent, label_text, initial_value=""):
        label = tk.Label(parent, text=label_text, font=("Arial", 10), bg="grey", fg="white")
        label.pack(anchor="w", padx=5, pady=3)
        entry = tk.Entry(parent, font=("Arial", 10), width=40)
        entry.insert(0, str(initial_value))
        entry.pack(padx=5, pady=3)
        return entry
    
    # Populate fields with current item values
    entries['Name'] = create_entry(scrollable_frame, "Item Name:", item_to_edit.Name)
    entries['Rarity'] = create_entry(scrollable_frame, "Rarity:", item_to_edit.Rarity)
    entries['Weight'] = create_entry(scrollable_frame, "Weight (kg):", item_to_edit.Weight)
    entries['SizeHeight'] = create_entry(scrollable_frame, "Size Height:", item_to_edit.SizeHeight)
    entries['SizeLength'] = create_entry(scrollable_frame, "Size Length:", item_to_edit.SizeLength)
    entries['Description'] = create_entry(scrollable_frame, "Description:", item_to_edit.Description)
    
    # Item-specific fields
    if current_submenu == ItemType.WEAPON:
        entries['Damage'] = create_entry(scrollable_frame, "Damage:", item_to_edit.Damage)
        entries['Range'] = create_entry(scrollable_frame, "Range:", item_to_edit.Range)
        entries['Control'] = create_entry(scrollable_frame, "Control:", item_to_edit.Control)
        entries['Handling'] = create_entry(scrollable_frame, "Handling:", item_to_edit.Handling)
        entries['Stability'] = create_entry(scrollable_frame, "Stability:", item_to_edit.Stability)
        entries['Accuracy'] = create_entry(scrollable_frame, "Accuracy:", item_to_edit.Accuracy)
        entries['ArmorPenetration'] = create_entry(scrollable_frame, "Armor Penetration:", item_to_edit.ArmorPenetration)
        entries['fireRate'] = create_entry(scrollable_frame, "Fire Rate (RPM):", item_to_edit.fireRate)
        entries['capacity'] = create_entry(scrollable_frame, "Capacity:", item_to_edit.capacity)
        entries['mode'] = create_entry(scrollable_frame, "Mode:", item_to_edit.mode)
        entries['muzzlevelocity'] = create_entry(scrollable_frame, "Muzzle Velocity (m/s):", item_to_edit.muzzlevelocity)
        entries['gunshotsound'] = create_entry(scrollable_frame, "Gunshot Sound Distance (m):", item_to_edit.gunshotsound)
        
    elif current_submenu == ItemType.WEARABLE:
        # Check if it's armor or gear based on the item type
        if item_to_edit.WearableType == "Armor":
            entries['ProtectionLevel'] = create_entry(scrollable_frame, "Protection Level:", item_to_edit.ProtectionLevel)
            entries['Durability'] = create_entry(scrollable_frame, "Durability:", item_to_edit.Durability)
            entries['ProtectedAreas'] = create_entry(scrollable_frame, "Protected Areas:", item_to_edit.ProtectedAreas)
            entries['ArmorEffect'] = create_entry(scrollable_frame, "Armor Effect:", item_to_edit.ArmorEffect)
            
        elif item_to_edit.WearableType == "Gear":
            entries['Slotspace'] = create_entry(scrollable_frame, "Slot Space:", item_to_edit.Slotspace)
            entries['GearEffect'] = create_entry(scrollable_frame, "Gear Effect:", item_to_edit.GearEffect)
        
    elif current_submenu == ItemType.COLLECTIBLE:
        entries['CollectibleType'] = create_entry(scrollable_frame, "Collectible Type:", item_to_edit.CollectibleType)
        entries['Source'] = create_entry(scrollable_frame, "Source Location:", item_to_edit.Source)
    
    # Save function
    def save_changes():
        try:
            # Update the item in place
            item_to_edit.Name = entries['Name'].get()
            item_to_edit.Rarity = int(entries['Rarity'].get())
            item_to_edit.Weight = float(entries['Weight'].get())
            item_to_edit.SizeHeight = int(entries['SizeHeight'].get())
            item_to_edit.SizeLength = int(entries['SizeLength'].get())
            item_to_edit.Description = entries['Description'].get()
            
            if current_submenu == ItemType.WEAPON:
                item_to_edit.Damage = int(entries['Damage'].get())
                item_to_edit.Range = int(entries['Range'].get())
                item_to_edit.Control = int(entries['Control'].get())
                item_to_edit.Handling = int(entries['Handling'].get())
                item_to_edit.Stability = int(entries['Stability'].get())
                item_to_edit.Accuracy = int(entries['Accuracy'].get())
                item_to_edit.ArmorPenetration = int(entries['ArmorPenetration'].get())
                item_to_edit.fireRate = int(entries['fireRate'].get())
                item_to_edit.capacity = int(entries['capacity'].get())
                item_to_edit.mode = entries['mode'].get()
                item_to_edit.muzzlevelocity = int(entries['muzzlevelocity'].get())
                item_to_edit.gunshotsound = int(entries['gunshotsound'].get())
                
            elif current_submenu == ItemType.WEARABLE:
                if item_to_edit.WearableType == "Armor":
                    item_to_edit.Durability = int(entries['Durability'].get())
                    item_to_edit.ProtectionLevel = entries['ProtectionLevel'].get()
                    item_to_edit.ArmorEffect = entries['ArmorEffect'].get()
                    item_to_edit.ProtectedAreas = entries['ProtectedAreas'].get()
                    
                elif item_to_edit.WearableType == "Gear":
                    item_to_edit.GearEffect = entries['GearEffect'].get()
                    item_to_edit.Slotspace = int(entries['Slotspace'].get())
                
            elif current_submenu == ItemType.COLLECTIBLE:
                item_to_edit.CollectibleType = entries['CollectibleType'].get()
                item_to_edit.Source = entries['Source'].get()
            
            # Show success message
            messagebox.showinfo("Success", "Item updated successfully!")
            popup.destroy()
            
            # Refresh the submenu to show updated item
            if current_submenu == ItemType.WEAPON:
                open_weapon_submenu(parent_window)
            elif current_submenu == ItemType.WEARABLE:
                open_gear_submenu(parent_window)
            elif current_submenu == ItemType.COLLECTIBLE:
                open_collectibles_submenu(parent_window)
                
        except ValueError:
            messagebox.showerror("Error", "Please enter valid data types for numeric fields")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    # Button frame at bottom
    button_frame = tk.Frame(popup, bg="grey")
    button_frame.pack(pady=10, fill="x")

    # Save button
    save_button = tk.Button(button_frame, text="Save Changes", command=save_changes, 
                           font=("Arial", 12), bg="green", fg="black", width=15, height=2)
    save_button.pack(side=tk.LEFT, padx=5)
    
    # Cancel button
    cancel_button = tk.Button(button_frame, text="Cancel", command=popup.destroy, 
                             font=("Arial", 12), bg="yellow", fg="black", width=15, height=2)
    cancel_button.pack(side=tk.LEFT, padx=5)

    # Delete button
    from Actions import delete_item
    delete_button = tk.Button(button_frame, text="Delete Item", 
                             command=lambda: delete_item(item_to_edit, popup, parent_window), 
                             font=("Arial", 12), bg="red", fg="black", width=15, height=2)
    delete_button.pack(side=tk.LEFT, padx=5)
    from DataManager import save_all_data
    save_all_data()  # Save after editing item

#Adds scroller for itemarraylists in submenus
def draw_scroller(window):
    # Create a frame to hold the listbox and scrollbar
    frame = tk.Frame(window)
    # LOCATION ADJUSTMENT
    frame.place(x=250, y=250)

    # Create a scrollbar
    scrollbar = tk.Scrollbar(frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Create a listbox and attach the scrollbar
    listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, width=27, height=20, font=("Stencil", 15))
    listbox.pack(side=tk.LEFT)

    # Configure the scrollbar to control the listbox
    scrollbar.config(command=listbox.yview)

    # Add items to the listbox depending on which submenu enum is selected (Fill in)
    from Actions import get_current_submenu
    from Itemdata import ItemType, weapon_list, wearable_list, collectible_list
    current_submenu = get_current_submenu()
    if (current_submenu == ItemType.WEAPON):
        for weapon in weapon_list:
            listbox.insert(tk.END, weapon.Name)
        draw_item_details(window, listbox)
    elif (current_submenu == ItemType.WEARABLE):
        for item in wearable_list:
            listbox.insert(tk.END, f"[{item.WearableType}] {item.Name}")
            draw_item_details(window, listbox)
    elif (current_submenu == ItemType.COLLECTIBLE):
        for collectible in collectible_list:
            listbox.insert(tk.END, collectible.Name)
            draw_item_details(window, listbox)

    # Help draw the Edit Item button
    from Actions import edit_selected_item
    edit_button = tk.Button(window, text="Edit Item", 
        command=lambda: edit_selected_item(window, listbox),
        font=("Stencil", 14), fg="black", bg="lightgrey", width=18, height=2)
    edit_button.place(x=15, y=615)

    #Help to draw searchbar
    draw_searchbar(window, listbox)
    window.mainloop()

#Takes the details of the item objects from arraylists and displays them in the textboxes            
def draw_item_details(window, listbox):
    from Actions import get_current_submenu
    from Itemdata import ItemType
    
    # Create a frame to hold 2 columns
    details_frame = tk.Frame(window, bg="green", relief=tk.SOLID, borderwidth=1)
    details_frame.place(x=572, y=522, width=980, height=225)
    
    # Create 2 columns within the frame
    left_column = tk.Frame(details_frame, bg="green")
    left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    right_column = tk.Frame(details_frame, bg="green")
    right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    # Create labels for both columns
    left_label = tk.Label(left_column, text="", justify=tk.LEFT, font=("Stencil", 11),  bg="green", anchor="nw", wraplength=350)
    left_label.pack(fill=tk.BOTH, expand=True)
    
    right_label = tk.Label(right_column, text="", justify=tk.CENTER, font=("Stencil", 12), bg="green", anchor="nw", wraplength=550)
    right_label.pack(fill=tk.BOTH, expand=True)
    
    extra_label = tk.Label(window, text= "", font=("Stencil", 9), bg="grey", fg="black")
    extra_label.place(x=1445, y=405)
    # Event handler for selection
    current_submenu = get_current_submenu()
    
    if current_submenu == ItemType.WEAPON:
        def on_select(event):   
            selected_index = listbox.curselection()
            if selected_index:
                selected_weapon = weapon_list[selected_index[0]]
                
                # Left column
                left_details = (
                    
                    f"Damage: {selected_weapon.Damage}\n"
                    f"Range: {selected_weapon.Range}\n"
                    f"Control: {selected_weapon.Control}\n"
                    f"Handling: {selected_weapon.Handling}\n"
                    f"Stability: {selected_weapon.Stability}\n"
                    f"Accuracy: {selected_weapon.Accuracy}\n"
                    f"Armor Penetration: {selected_weapon.ArmorPenetration}\n"
                    f"Fire Rate: {selected_weapon.fireRate} RPM\n"
                    f"Capacity: {selected_weapon.capacity}\n"
                    f"Mode: {selected_weapon.mode}\n"
                    f"Muzzle Velocity: {selected_weapon.muzzlevelocity} m/s\n"
                    f"Gunshot Sound: {selected_weapon.gunshotsound} dB"
                )
                
                # Right column
                right_details = (
                    f"Name:\n {selected_weapon.Name}\n\n"
                    f"Description: \n{selected_weapon.Description}\n"
                )

                # Extra Info
                extra_details = (
                    f"Weight: {selected_weapon.Weight} kg\n"
                )
                draw_size_grid(window, selected_weapon)
                draw_item_img(window, selected_weapon, 580, 253)
                left_label.config(text=left_details)
                right_label.config(text=right_details)
                extra_label.config(text=extra_details)

        listbox.bind("<<ListboxSelect>>", on_select)
    
    elif current_submenu == ItemType.WEARABLE:
        def on_select(event):
            selected_index = listbox.curselection()
            if selected_index:
                item = wearable_list[selected_index[0]]
                
                if item.WearableType == "Gear":
                    # Left column
                    left_details = (
                        f"Type: {item.WearableType}\n"
                        f"Slot Space: {item.Slotspace}\n\n"
                    )
                    
                    # Right column
                    right_details = (
                        f"Name:\n{item.Name}\n\n"
                        f"Description: \n{item.Description}\n"
                    )

                    # Extra Info
                    extra_details = (
                        f"Weight: {item.Weight} kg\n"
                    )
                    if item.GearEffect:
                        left_details += f"Gear Effect: {item.GearEffect}\n"
                        
                elif item.WearableType == "Armor":
                    # Left column
                    left_details = (
                        f"Type: {item.WearableType}\n"
                        f"Protection Level: {item.ProtectionLevel}\n"
                        f"Durability: {item.Durability}\n"
                        f"Protected Areas: {item.ProtectedAreas}\n\n"
                    )
                    
                    # Right column
                    right_details = (
                        f"Name: \n{item.Name}\n\n"
                        f"Description: \n{item.Description}\n"
                    )

                    # Extra Info
                    extra_details = (
                        f"Weight: {item.Weight} kg\n"
                    )

                    if item.ArmorEffect:
                        left_details += f"Armor Effect: {item.ArmorEffect}\n"
                draw_size_grid(window, item)
                draw_item_img(window, item, 580, 253)
                left_label.config(text=left_details)
                right_label.config(text=right_details)
                extra_label.config(text=extra_details)

        listbox.bind("<<ListboxSelect>>", on_select)
    
    elif current_submenu == ItemType.COLLECTIBLE:
        def on_select(event):
            selected_index = listbox.curselection()
            if selected_index:
                selected_collectible = collectible_list[selected_index[0]]
                
                # Left column
                left_details = (
                    f"Type: {selected_collectible.CollectibleType}\n"
                    f"Source: {selected_collectible.Source}\n"
                    f"Rarity: {selected_collectible.Rarity}\n"
                )
                
                # Right column
                right_details = (
                    f"Name: \n{selected_collectible.Name}\n\n"
                    f"Description: \n{selected_collectible.Description}\n"
                )

                # Extra Info
                extra_details = (
                    f"Weight: {selected_collectible.Weight} kg\n"
                )
                draw_size_grid(window, selected_collectible)
                draw_item_img(window, selected_collectible, 580, 253)
                left_label.config(text=left_details)
                right_label.config(text=right_details)
                extra_label.config(text=extra_details)

        listbox.bind("<<ListboxSelect>>", on_select)

#when i finish snipping all the images for items(how am i gonna allow the user to upload an image i have no clue)
def draw_item_img(window, item, x,y):
    from PIL import Image,ImageTk

    #clear cache for new image
    for widget in window.winfo_children():
        if hasattr(widget, "name") and widget.name == "item_image_label":
            widget.destroy()
    
    try:
        #Tries to load path to construct the image
        cleaned_name = item.Name.replace(" ", "_").replace("-", '_').upper()
        image_path = f"IMG/{cleaned_name}.png"

        #Load the image
        image = Image.open(image_path)

        #Resizing the image
        image = image.resize((700, 250), Image.LANCZOS)
        photo = ImageTk.PhotoImage(image)

        #putting it in a label so i can throw it around like a broken bottle
        image_label = tk.Label(window, image=photo, bg= "grey", relief = tk.SOLID, borderwidth=2)
        image_label.image = photo
        image_label.name = "item_image_label"
        image_label.place(x=x, y=y)
    except FileNotFoundError:
        #you fucked up jon where the fuck is the image
        placeholder = tk.Label(window, text = "NO IMAGE AVALIABLE", font = ("Stencil", 20), bg = "black", fg = "pink", relief = tk.SOLID, borderwidth=2)
        placeholder.name = "item_image_label"
        placeholder.place(x=x, y=y, width=700, height=250)
    except Exception as e:
        #To handle other errors
        error_label = tk.Label(window, text="Some other error, Good luck finding out.", font =("Stencil", 10))
        error_label.place(x=x, y=y, width = 700, height = 250)

#Draw canvas for mainmenu usage
def draw_main_menu(window):
    canvas = tk.Canvas(window, width=955, height=500, bg="grey")
    # LOCATION ADJUSTMENT
    canvas.place(x=300, y=250)

#Reusable code for buttons
def draw_main_menu_option(window, text, command, x, y):
    button = tk.Button(window, text=text, command=command, font=("Stencil", 14), fg="black", bg="lightgrey", width=18, height=2)
    button.place(x=x, y=y)

#Draw canvas for submenu usage
def draw_sub_menu(window):
    from Actions import Reopen_Mainwindow, edit_selected_item
    from tkinter import Listbox
    canvas = tk.Canvas(window, width=1300, height=500, bg="grey")
    # LOCATION ADJUSTMENT
    canvas.place(x=250, y=250)
    #Adding title text at top
    label_frame = tk.Frame(window, bg="black")
    label_frame.pack(pady=10)
    label2 = tk.Label(label_frame, text="Delta Force", font=("Stencil", 40), bg="black", fg="green")
    label2.pack(side="left")
    label3 = tk.Label(label_frame, text=" Database", font=("Stencil", 40), bg="black", fg="white")
    label3.pack(side="left")
    #Adding menu buttons to swap
    draw_main_menu_option(window, "View Weapons", lambda: open_weapon_submenu(window), 15, 250)
    draw_main_menu_option(window, "View Gear", lambda: open_gear_submenu(window), 15, 330)
    draw_main_menu_option(window, "View Collectibles", lambda: open_collectibles_submenu(window), 15, 405)
    draw_main_menu_option(window, "Add Item", lambda: draw_input_form(window), 15, 535)
    #draw_main_menu_option(window, "Edit Item", lambda: edit_selected_item(window, current_listbox), 15, 615)
    draw_main_menu_option(window, "Return to Menu", lambda: Reopen_Mainwindow(window), 15, 695)

#Final touches for main menu display functionality
def draw_main_menu_final(window):
    #-------------------------
    #Drawing Option 1
    #-------------------------
    # Load the image
    image = Image.open("IMG/Weapon.png")  # Make sure the path is correct
    # Resize the image to desired dimensions (width x height)
    image = image.resize((300, 460), Image.LANCZOS)  # LANCZOS gives high-quality resizing
    # Convert to Tkinter-compatible image
    photo = ImageTk.PhotoImage(image)
    # Display it in a label
    image_label = tk.Label(window, image=photo, bg="black")
    image_label.image = photo  # Prevent garbage collection
    image_label.place(x=315, y=270)  # Adjust position as needed
    draw_main_menu_option(window, "View Weapons", lambda: open_weapon_submenu(window), 355, 670)
    #-------------------------
    #Drawing Option 2
    #-------------------------
    # Load the image
    image = Image.open("IMG/Gear.png")  # Make sure the path is correct
    # Resize the image to desired dimensions (width x height)
    image = image.resize((300, 460), Image.LANCZOS)  # LANCZOS gives high-quality resizing
    # Convert to Tkinter-compatible image
    photo = ImageTk.PhotoImage(image)
    # Display it in a label
    image_label = tk.Label(window, image=photo, bg="black")
    image_label.image = photo  # Prevent garbage collection
    image_label.place(x=630, y=270)  # Adjust position as needed
    draw_main_menu_option(window, "View Gear", lambda: open_gear_submenu(window), 670, 670)
    #-------------------------
    #Drawing Option 3
    #-------------------------
    # Load the image
    image = Image.open("IMG/Item.png")  # Make sure the path is correct
    # Resize the image to desired dimensions (width x height)
    image = image.resize((290, 460), Image.LANCZOS)  # LANCZOS gives high-quality resizing
    # Convert to Tkinter-compatible image
    photo = ImageTk.PhotoImage(image)
    # Display it in a label
    image_label = tk.Label(window, image=photo, bg="black")
    image_label.image = photo  # Prevent garbage collection
    image_label.place(x=945, y=270)  # Adjust position as needed
    draw_main_menu_option(window, "View Collectibles", lambda: open_collectibles_submenu(window), 975, 670)

# Function to draw the Quit button(Should be on every page)
def draw_quit_button(window, x, y):
    from Actions import quit_option
    quit_button = tk.Button(window, text="Quit", command=quit_option, font=("Arial", 14), fg="red", bg="black", width=12, height=2)
    quit_button.place(x=x, y=y)

#Function to draw item details for the specific search result list based on selection
def draw_search_item_details(window, item):
    from Itemdata import ItemType
    
    # Create a frame to hold 2 columns
    details_frame = tk.Frame(window, bg="green", relief=tk.SOLID, borderwidth=1)
    details_frame.place(x=572, y=522, width=980, height=225)
    
    # Clear previous details
    for widget in details_frame.winfo_children():
        widget.destroy()
    
    # Create 2 columns within the frame
    left_column = tk.Frame(details_frame, bg="green")
    left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    right_column = tk.Frame(details_frame, bg="green")
    right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    # Create labels for both columns
    left_label = tk.Label(left_column, text="", justify=tk.LEFT, font=("Stencil", 11), bg="green", anchor="nw", wraplength=350)
    left_label.pack(fill=tk.BOTH, expand=True)
    
    right_label = tk.Label(right_column, text="", justify=tk.CENTER, font=("Stencil", 12), bg="green", anchor="nw", wraplength=550)
    right_label.pack(fill=tk.BOTH, expand=True)
    
    extra_label = tk.Label(window, text="", font=("Stencil", 9), bg="grey", fg="black")
    extra_label.place(x=1445, y=405)
    
    # Determine item type and display details
    item_type = type(item).__name__
    
    if item_type == "WeaponItem":
        left_details = (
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
        right_details = (
            f"Name:\n {item.Name}\n\n"
            f"Description: \n{item.Description}\n"
        )
        extra_details = f"Weight: {item.Weight} kg\n"
        
    elif item_type == "ArmorItem":
        left_details = (
            f"Type: {item.WearableType}\n"
            f"Protection Level: {item.ProtectionLevel}\n"
            f"Durability: {item.Durability}\n"
            f"Protected Areas: {item.ProtectedAreas}\n"
        )
        if item.ArmorEffect:
            left_details += f"Armor Effect: {item.ArmorEffect}\n"
        
        right_details = (
            f"Name: \n{item.Name}\n\n"
            f"Description: \n{item.Description}\n"
        )
        extra_details = f"Weight: {item.Weight} kg\n"
        
    elif item_type == "GearItem":
        left_details = (
            f"Type: {item.WearableType}\n"
            f"Slot Space: {item.Slotspace}\n\n"
        )
        if item.GearEffect:
            left_details += f"Gear Effect: {item.GearEffect}\n"
        
        right_details = (
            f"Name:\n{item.Name}\n\n"
            f"Description: \n{item.Description}\n"
        )
        extra_details = f"Weight: {item.Weight} kg\n"
        
    elif item_type == "CollectibleItem":
        left_details = (
            f"Type: {item.CollectibleType}\n"
            f"Source: {item.Source}\n"
            f"Rarity: {item.Rarity}\n"
        )
        right_details = (
            f"Name: \n{item.Name}\n\n"
            f"Description: \n{item.Description}\n"
        )
        extra_details = f"Weight: {item.Weight} kg\n"
    
    from Draw_UI import draw_size_grid, draw_item_img
    draw_size_grid(window, item)
    draw_item_img(window, item, 580, 253)
    left_label.config(text=left_details)
    right_label.config(text=right_details)
    extra_label.config(text=extra_details)
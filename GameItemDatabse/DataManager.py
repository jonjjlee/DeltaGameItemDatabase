# DataManager.py - Handles all JSON file operations for item data storage
# 
# CONTENTS MENU:
#
# save_all_data (Saves all items from weapon_list, armor_list, gear_list, and collectible_list to itemdata.json)
#
# load_all_data (Loads all items from itemdata.json into the respective lists, returns True if successful, False otherwise)
#
# weapon_to_dict (Converts a WeaponItem object to a dictionary for JSON serialization)
#
# dict_to_weapon (Converts a dictionary from JSON back into a WeaponItem object)
#
# armor_to_dict (Converts an ArmorItem object to a dictionary for JSON serialization)
#
# dict_to_armor (Converts a dictionary from JSON back into an ArmorItem object)
#
# gear_to_dict (Converts a GearItem object to a dictionary for JSON serialization)
#
# dict_to_gear (Converts a dictionary from JSON back into a GearItem object)
#
# collectible_to_dict (Converts a CollectibleItem object to a dictionary for JSON serialization)
#
# dict_to_collectible (Converts a dictionary from JSON back into a CollectibleItem object)
#
import json
import os
from pathlib import Path
from Itemdata import (
    WeaponItem, ArmorItem, GearItem, CollectibleItem, 
    weapon_list, armor_list, gear_list, collectible_list, wearable_list
)

# File path for the JSON data storage
DATA_FILE = "itemdata.json"

def save_all_data():
    try:
        data = {
            "weapons": [weapon_to_dict(w) for w in weapon_list],
            "armor": [armor_to_dict(a) for a in armor_list],
            "gear": [gear_to_dict(g) for g in gear_list],
            "collectibles": [collectible_to_dict(c) for c in collectible_list]
        }
        
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"Data saved successfully to {DATA_FILE}")
        return True
    except Exception as e:
        print(f"Error saving data: {str(e)}")
        return False

def load_all_data():
    try:
        if not os.path.exists(DATA_FILE):
            print(f"No existing data file found at {DATA_FILE}. Using default data.")
            return False
        
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        
        # Clear existing lists
        weapon_list.clear()
        armor_list.clear()
        gear_list.clear()
        collectible_list.clear()
        wearable_list.clear()
        
        # Load weapons
        for weapon_data in data.get("weapons", []):
            weapon = dict_to_weapon(weapon_data)
            weapon_list.append(weapon)
        
        # Load armor
        for armor_data in data.get("armor", []):
            armor = dict_to_armor(armor_data)
            armor_list.append(armor)
            wearable_list.append(armor)
        
        # Load gear
        for gear_data in data.get("gear", []):
            gear = dict_to_gear(gear_data)
            gear_list.append(gear)
            wearable_list.append(gear)
        
        # Load collectibles
        for collectible_data in data.get("collectibles", []):
            collectible = dict_to_collectible(collectible_data)
            collectible_list.append(collectible)
        
        print(f"Data loaded successfully from {DATA_FILE}")
        return True
    except Exception as e:
        print(f"Error loading data: {str(e)}")
        return False

# ============= WEAPON CONVERSION FUNCTIONS =============
def weapon_to_dict(weapon):
    return {
        "type": "weapon",
        "Rarity": weapon.Rarity,
        "Name": weapon.Name,
        "Weight": weapon.Weight,
        "SizeHeight": weapon.SizeHeight,
        "SizeLength": weapon.SizeLength,
        "Description": weapon.Description,
        "Damage": weapon.Damage,
        "Range": weapon.Range,
        "Control": weapon.Control,
        "Handling": weapon.Handling,
        "Stability": weapon.Stability,
        "Accuracy": weapon.Accuracy,
        "ArmorPenetration": weapon.ArmorPenetration,
        "fireRate": weapon.fireRate,
        "capacity": weapon.capacity,
        "mode": weapon.mode,
        "muzzlevelocity": weapon.muzzlevelocity,
        "gunshotsound": weapon.gunshotsound
    }

def dict_to_weapon(data):
    return WeaponItem(
        Rarity=data["Rarity"],
        Name=data["Name"],
        Weight=data["Weight"],
        SizeHeight=data["SizeHeight"],
        SizeLength=data["SizeLength"],
        Description=data["Description"],
        Damage=data["Damage"],
        Range=data["Range"],
        Control=data["Control"],
        Handling=data["Handling"],
        Stability=data["Stability"],
        Accuracy=data["Accuracy"],
        ArmorPenetration=data["ArmorPenetration"],
        fireRate=data["fireRate"],
        capacity=data["capacity"],
        mode=data["mode"],
        muzzlevelocity=data["muzzlevelocity"],
        gunshotsound=data["gunshotsound"]
    )

# ============= ARMOR CONVERSION FUNCTIONS =============
def armor_to_dict(armor):
    return {
        "type": "armor",
        "Rarity": armor.Rarity,
        "Name": armor.Name,
        "Weight": armor.Weight,
        "SizeHeight": armor.SizeHeight,
        "SizeLength": armor.SizeLength,
        "Description": armor.Description,
        "Durability": armor.Durability,
        "ProtectionLevel": armor.ProtectionLevel,
        "ArmorEffect": armor.ArmorEffect,
        "ProtectedAreas": armor.ProtectedAreas
    }

def dict_to_armor(data):
    return ArmorItem(
        Rarity=data["Rarity"],
        Name=data["Name"],
        Weight=data["Weight"],
        SizeHeight=data["SizeHeight"],
        SizeLength=data["SizeLength"],
        Description=data["Description"],
        Durability=data["Durability"],
        ProtectionLevel=data["ProtectionLevel"],
        ArmorEffect=data["ArmorEffect"],
        ProtectedAreas=data["ProtectedAreas"]
    )

# ============= GEAR CONVERSION FUNCTIONS =============
def gear_to_dict(gear):
    return {
        "type": "gear",
        "Rarity": gear.Rarity,
        "Name": gear.Name,
        "Weight": gear.Weight,
        "SizeHeight": gear.SizeHeight,
        "SizeLength": gear.SizeLength,
        "Description": gear.Description,
        "GearEffect": gear.GearEffect,
        "Slotspace": gear.Slotspace
    }

def dict_to_gear(data):
    return GearItem(
        Rarity=data["Rarity"],
        Name=data["Name"],
        Weight=data["Weight"],
        SizeHeight=data["SizeHeight"],
        SizeLength=data["SizeLength"],
        Description=data["Description"],
        GearEffect=data["GearEffect"],
        Slotspace=data["Slotspace"]
    )

# ============= COLLECTIBLE CONVERSION FUNCTIONS =============
def collectible_to_dict(collectible):
    return {
        "type": "collectible",
        "Rarity": collectible.Rarity,
        "Name": collectible.Name,
        "Weight": collectible.Weight,
        "SizeHeight": collectible.SizeHeight,
        "SizeLength": collectible.SizeLength,
        "Description": collectible.Description,
        "CollectibleType": collectible.CollectibleType,
        "Source": collectible.Source
    }

def dict_to_collectible(data):
    return CollectibleItem(
        Rarity=data["Rarity"],
        Name=data["Name"],
        Weight=data["Weight"],
        SizeHeight=data["SizeHeight"],
        SizeLength=data["SizeLength"],
        Description=data["Description"],
        CollectibleType=data["CollectibleType"],
        Source=data["Source"]
    )
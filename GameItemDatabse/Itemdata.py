# Multiple classes for different item types in the game
# Each item would have some of the following attributes:
# Rarity, Name, Weight, SizeHeight, SizeLength, Type, Description   
#E.G Item("Red", "HA-2 Ballistic Vest", 6.86KG, 4, 4, "Ballistic Vest", "An Iteration based on the Hvk-2 Heavy Vest. Meets ballistic standards Lv 6. but serverly affects speed and handling.", 115)


from enum import Enum
#Enum for item type scroller
class ItemType(Enum):
    WEAPON = "Weapon"
    WEARABLE = "Wearable"
    COLLECTIBLE = "Collectible"


# Base class
class Item:
    def __init__(self, Rarity, Name, Weight, SizeHeight, SizeLength, Description):
        self.Rarity = Rarity
        self.Name = Name
        self.Weight = Weight
        self.SizeHeight = SizeHeight
        self.SizeLength = SizeLength
        self.Description = Description


# Wearable class - parent class for Armor and Gear
class WearableItem(Item):
    def __init__(self, Rarity, Name, Weight, SizeHeight, SizeLength, Description, WearableType):
        super().__init__(Rarity, Name, Weight, SizeHeight, SizeLength, Description)
        self.WearableType = WearableType  # "Armor" or "Gear"


# Armor item - child of Wearable
class ArmorItem(WearableItem):
    def __init__(self, Rarity, Name, Weight, SizeHeight, SizeLength, Description, Durability, ProtectionLevel, ArmorEffect, ProtectedAreas):
        super().__init__(Rarity, Name, Weight, SizeHeight, SizeLength, Description, "Armor")
        self.Durability = Durability
        self.ProtectionLevel = ProtectionLevel
        self.ArmorEffect = ArmorEffect
        self.ProtectedAreas = ProtectedAreas


# Gear item - child of Wearable
class GearItem(WearableItem):
    def __init__(self, Rarity, Name, Weight, SizeHeight, SizeLength, Description, GearEffect, Slotspace):
        super().__init__(Rarity, Name, Weight, SizeHeight, SizeLength, Description, "Gear")
        self.GearEffect = GearEffect
        self.Slotspace = Slotspace


# Weapon item
class WeaponItem(Item):
    def __init__(self, Rarity, Name, Weight, SizeHeight, SizeLength, Description, Damage, Range, Control, Handling, Stability, Accuracy, ArmorPenetration, fireRate, capacity, mode, muzzlevelocity, gunshotsound):
        super().__init__(Rarity, Name, Weight, SizeHeight, SizeLength, Description)
        self.Damage = Damage
        self.Range = Range
        self.Control = Control
        self.Handling = Handling
        self.Stability = Stability
        self.Accuracy = Accuracy
        self.ArmorPenetration = ArmorPenetration
        self.fireRate = fireRate
        self.capacity = capacity
        self.mode = mode
        self.muzzlevelocity = muzzlevelocity
        self.gunshotsound = gunshotsound


# Collectible item
class CollectibleItem(Item):
    def __init__(self, Rarity, Name, Weight, SizeHeight, SizeLength, Description, CollectibleType, Source):
        super().__init__(Rarity, Name, Weight, SizeHeight, SizeLength, Description)
        self.CollectibleType = CollectibleType
        self.Source = Source



# Initialize lists (empty at first, will be populated from JSON)
weapon_list = []
armor_list = []
gear_list = []
collectible_list = []
wearable_list = []
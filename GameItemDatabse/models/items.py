"""
model layer for items, including armor, gear, weapons, and collectibles. Each item type is represented as a dataclass with relevant attributes. The base class `Item` defines common attributes and methods, while subclasses implement specific item types with additional properties.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict


@dataclass
class Item:
    Rarity: int
    Name: str
    Weight: float
    SizeHeight: int
    SizeLength: int
    Description: str

    def type_name(self) -> str:
        raise NotImplementedError

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["type"] = self.type_name()
        return data


@dataclass
class ArmorItem(Item):
    Durability: int = 0
    ProtectionLevel: str = ""
    ArmorEffect: str = ""
    ProtectedAreas: str = ""
    WearableType: str = field(default="Armor", init=False)

    def type_name(self) -> str:
        return "armor"

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "ArmorItem":
        return ArmorItem(
            Rarity=data["Rarity"], Name=data["Name"], Weight=data["Weight"],
            SizeHeight=data["SizeHeight"], SizeLength=data["SizeLength"],
            Description=data["Description"], Durability=data["Durability"],
            ProtectionLevel=data["ProtectionLevel"], ArmorEffect=data["ArmorEffect"],
            ProtectedAreas=data["ProtectedAreas"],
        )


@dataclass
class GearItem(Item):
    GearEffect: str = ""
    Slotspace: int = 0
    WearableType: str = field(default="Gear", init=False)

    def type_name(self) -> str:
        return "gear"

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "GearItem":
        return GearItem(
            Rarity=data["Rarity"], Name=data["Name"], Weight=data["Weight"],
            SizeHeight=data["SizeHeight"], SizeLength=data["SizeLength"],
            Description=data["Description"], GearEffect=data["GearEffect"],
            Slotspace=data["Slotspace"],
        )


@dataclass
class WeaponItem(Item):
    Damage: int = 0
    Range: int = 0
    Control: int = 0
    Handling: int = 0
    Stability: int = 0
    Accuracy: int = 0
    ArmorPenetration: int = 0
    fireRate: int = 0
    capacity: int = 0
    mode: str = ""
    muzzlevelocity: int = 0
    gunshotsound: int = 0

    def type_name(self) -> str:
        return "weapon"

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "WeaponItem":
        fields = ["Rarity", "Name", "Weight", "SizeHeight", "SizeLength", "Description",
                  "Damage", "Range", "Control", "Handling", "Stability", "Accuracy",
                  "ArmorPenetration", "fireRate", "capacity", "mode",
                  "muzzlevelocity", "gunshotsound"]
        return WeaponItem(**{f: data[f] for f in fields})


@dataclass
class CollectibleItem(Item):
    CollectibleType: str = ""
    Source: str = ""

    def type_name(self) -> str:
        return "collectible"

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "CollectibleItem":
        return CollectibleItem(
            Rarity=data["Rarity"], Name=data["Name"], Weight=data["Weight"],
            SizeHeight=data["SizeHeight"], SizeLength=data["SizeLength"],
            Description=data["Description"], CollectibleType=data["CollectibleType"],
            Source=data["Source"],
        )


# Convenience: which model classes count as "wearable" for the combined list
WEARABLE_TYPES = (ArmorItem, GearItem)

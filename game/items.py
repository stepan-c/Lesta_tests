from dataclasses import dataclass
from typing import Optional
import json


@dataclass
class Weapon:
    """Класс оружия"""
    id: str
    name: str
    damage: int
    description: str

    @classmethod
    def from_dict(cls, data: dict) -> 'Weapon':
        return cls(
            id=data['id'],
            name=data['name'],
            damage=data['damage'],
            description=data['description']
        )


@dataclass
class Armor:
    """Класс брони"""
    id: str
    name: str
    defense: int
    description: str

    @classmethod
    def from_dict(cls, data: dict) -> 'Armor':
        return cls(
            id=data['id'],
            name=data['name'],
            defense=data['defense'],
            description=data['description']
        )


class ItemLoader:
    """Загрузчик предметов"""

    @staticmethod
    def load_weapons(filepath: str) -> dict[str, Weapon]:
        """Загрузить оружие из JSON"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        weapons = {}
        for weapon_data in data.get('weapons', []):
            weapon = Weapon.from_dict(weapon_data)
            weapons[weapon.id] = weapon

        return weapons

    @staticmethod
    def load_armor(filepath: str) -> dict[str, Armor]:
        """Загрузить броню из JSON"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        armor_items = {}
        for armor_data in data.get('armor', []):
            armor = Armor.from_dict(armor_data)
            armor_items[armor.id] = armor

        return armor_items
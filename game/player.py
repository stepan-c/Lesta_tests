from dataclasses import dataclass, field
from typing import Optional
from .items import Weapon, Armor


@dataclass
class Player:
    """Класс игрока"""
    name: str
    health: int
    max_health: int
    attack: int
    defense: int
    weapon: Optional[Weapon] = None
    armor: Optional[Armor] = None
    inventory: dict = field(default_factory=dict)

    def take_damage(self, damage: int) -> int:
        """Получить урон с учетом защиты"""
        actual_damage = max(1, damage - (self.defense + (self.armor.defense if self.armor else 0)))
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def heal(self, amount: int) -> int:
        """Восстановить здоровье"""
        old_health = self.health
        self.health = min(self.max_health, self.health + amount)
        return self.health - old_health

    def is_alive(self) -> bool:
        """Проверить, жив ли игрок"""
        return self.health > 0

    def get_attack_power(self) -> int:
        """Получить силу атаки с оружием"""
        return self.attack + (self.weapon.damage if self.weapon else 0)

    def get_defense_power(self) -> int:
        """Получить защиту с броней"""
        return self.defense + (self.armor.defense if self.armor else 0)

    def equip_weapon(self, weapon: Weapon) -> None:
        """Экипировать оружие"""
        self.weapon = weapon

    def equip_armor(self, armor: Armor) -> None:
        """Экипировать броню"""
        self.armor = armor

    def add_to_inventory(self, item_id: str, item: object) -> None:
        """Добавить предмет в инвентарь"""
        self.inventory[item_id] = item

    def get_status(self) -> str:
        """Получить статус игрока"""
        weapon_name = self.weapon.name if self.weapon else "Нет"
        armor_name = self.armor.name if self.armor else "Нет"

        return (
            f"Игрок: {self.name}\n"
            f"Здоровье: {self.health}/{self.max_health}\n"
            f"Атака: {self.get_attack_power()} (база: {self.attack})\n"
            f"Защита: {self.get_defense_power()} (база: {self.defense})\n"
            f"Оружие: {weapon_name}\n"
            f"Броня: {armor_name}\n"
            f"Предметов в инвентаре: {len(self.inventory)}"
        )
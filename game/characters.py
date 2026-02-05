from dataclasses import dataclass


@dataclass
class Character:
    """Базовый класс персонажа"""
    name: str
    health: int
    attack: int
    defense: int
    description: str = ""

    def take_damage(self, damage: int) -> int:
        """Получить урон с учетом защиты"""
        actual_damage = max(1, damage - self.defense)
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def is_alive(self) -> bool:
        """Проверить, жив ли персонаж"""
        return self.health > 0
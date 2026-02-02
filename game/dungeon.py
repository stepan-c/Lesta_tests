import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from .items import ItemLoader


@dataclass
class Enemy:
    """Класс противника"""
    id: str
    name: str
    health: int
    attack: int
    defense: int
    description: str

    @classmethod
    def from_dict(cls, data: dict) -> 'Enemy':
        return cls(
            id=data['id'],
            name=data['name'],
            health=data['health'],
            attack=data['attack'],
            defense=data['defense'],
            description=data['description']
        )

    def take_damage(self, damage: int) -> int:
        """Получить урон"""
        actual_damage = max(1, damage - self.defense)
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def is_alive(self) -> bool:
        """Проверить, жив ли противник"""
        return self.health > 0


@dataclass
class Room:
    """Класс комнаты"""
    id: str
    name: str
    description: str
    directions: Dict[str, str]
    has_enemy: bool
    enemy_id: Optional[str] = None
    has_treasure: bool = False
    visited: bool = False
    enemy: Optional[Enemy] = None
    treasure: Optional[dict] = None

    def get_description(self) -> str:
        """Получить описание комнаты"""
        desc = f"{self.name}\n{self.description}\n"

        if self.has_enemy and self.enemy and self.enemy.is_alive():
            desc += f"\nВ комнате находится {self.enemy.name}! {self.enemy.description}"

        if self.has_treasure and self.treasure:
            desc += f"\nВы видите {self.treasure['name']}!"

        desc += "\n\nВыходы: " + ", ".join(self.directions.keys())
        return desc


class Dungeon:
    """Класс подземелья"""

    def __init__(self, rooms_file: str, enemies_file: str, weapons_file: str, armor_file: str):
        self.rooms: Dict[str, Room] = {}
        self.enemies: Dict[str, Enemy] = {}
        self.current_room_id: Optional[str] = None
        self.item_loader = ItemLoader()

        self.load_enemies(enemies_file)
        self.load_rooms(rooms_file)
        self.load_items(weapons_file, armor_file)

    def load_enemies(self, filepath: str) -> None:
        """Загрузить противников"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        for enemy_data in data.get('enemies', []):
            enemy = Enemy.from_dict(enemy_data)
            self.enemies[enemy.id] = enemy

    def load_rooms(self, filepath: str) -> None:
        """Загрузить комнаты"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        for room_data in data.get('rooms', []):
            room = Room(
                id=room_data['id'],
                name=room_data['name'],
                description=room_data['description'],
                directions=room_data['directions'],
                has_enemy=room_data['has_enemy'],
                enemy_id=room_data.get('enemy_id'),
                has_treasure=room_data.get('has_treasure', False)
            )

            # Добавляем врага если есть
            if room.has_enemy and room.enemy_id and room.enemy_id in self.enemies:
                room.enemy = Enemy.from_dict({
                    **vars(self.enemies[room.enemy_id])
                })

            self.rooms[room.id] = room

        # Устанавливаем первую комнату как стартовую
        if self.rooms:
            self.current_room_id = next(iter(self.rooms))
            self.rooms[self.current_room_id].visited = True

    def load_items(self, weapons_file: str, armor_file: str) -> None:
        """Загрузить предметы для сокровищ"""
        weapons = self.item_loader.load_weapons(weapons_file)
        armor = self.item_loader.load_armor(armor_file)

        # Распределяем предметы по комнатам с сокровищами
        weapon_list = list(weapons.values())
        armor_list = list(armor.values())

        treasure_rooms = [r for r in self.rooms.values() if r.has_treasure]

        for i, room in enumerate(treasure_rooms):
            if i < len(weapon_list):
                room.treasure = {
                    'type': 'weapon',
                    'name': weapon_list[i].name,
                    'item': weapon_list[i]
                }
            elif i - len(weapon_list) < len(armor_list):
                armor_item = armor_list[i - len(weapon_list)]
                room.treasure = {
                    'type': 'armor',
                    'name': armor_item.name,
                    'item': armor_item
                }

    def move(self, direction: str) -> Tuple[bool, str]:
        """Переместиться в другую комнату"""
        current_room = self.get_current_room()

        if direction not in current_room.directions:
            return False, f"Нельзя пойти {direction}"

        next_room_id = current_room.directions[direction]

        if next_room_id not in self.rooms:
            return False, f"Комната {next_room_id} не найдена"

        self.current_room_id = next_room_id
        next_room = self.rooms[next_room_id]
        next_room.visited = True

        return True, f"Вы перешли в {next_room.name}"

    def get_current_room(self) -> Room:
        """Получить текущую комнату"""
        return self.rooms[self.current_room_id]

    def get_available_directions(self) -> List[str]:
        """Получить доступные направления"""
        return list(self.get_current_room().directions.keys())

    def has_enemy_in_current_room(self) -> bool:
        """Есть ли враг в текущей комнате"""
        room = self.get_current_room()
        return room.has_enemy and room.enemy and room.enemy.is_alive()

    def has_treasure_in_current_room(self) -> bool:
        """Есть ли сокровище в текущей комнате"""
        room = self.get_current_room()
        return room.has_treasure and room.treasure is not None

    def take_treasure(self) -> Optional[dict]:
        """Взять сокровище из комнаты"""
        room = self.get_current_room()
        if room.has_treasure and room.treasure:
            treasure = room.treasure
            room.treasure = None
            room.has_treasure = False
            return treasure
        return None
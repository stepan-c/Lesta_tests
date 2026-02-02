import json
import random
from typing import Dict, List, Any


class DataGenerator:
    """Генератор тестовых данных"""

    @staticmethod
    def generate_test_dungeon() -> Dict[str, Any]:
        """Сгенерировать тестовое подземелье"""
        return {
            "rooms": [
                {
                    "id": "test_room1",
                    "name": "Тестовая комната 1",
                    "description": "Тестовая комната для отладки",
                    "directions": {"east": "test_room2"},
                    "has_enemy": False,
                    "has_treasure": False
                },
                {
                    "id": "test_room2",
                    "name": "Тестовая комната 2",
                    "description": "Еще одна тестовая комната",
                    "directions": {"west": "test_room1"},
                    "has_enemy": True,
                    "enemy_id": "test_goblin",
                    "has_treasure": True
                }
            ]
        }

    @staticmethod
    def generate_test_enemies() -> Dict[str, Any]:
        """Сгенерировать тестовых врагов"""
        return {
            "enemies": [
                {
                    "id": "test_goblin",
                    "name": "Тестовый гоблин",
                    "health": 20,
                    "attack": 5,
                    "defense": 1,
                    "description": "Тестовый враг для отладки"
                }
            ]
        }

    @staticmethod
    def save_test_data():
        """Сохранить тестовые данные"""
        dungeon_data = DataGenerator.generate_test_dungeon()
        enemies_data = DataGenerator.generate_test_enemies()

        with open('test_dungeon.json', 'w', encoding='utf-8') as f:
            json.dump(dungeon_data, f, indent=2, ensure_ascii=False)

        with open('test_enemies.json', 'w', encoding='utf-8') as f:
            json.dump(enemies_data, f, indent=2, ensure_ascii=False)
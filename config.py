import json
import os
from typing import Dict, Any


class GameConfig:
    """Конфигурация игры"""

    # Пути к файлам данных
    DATA_DIR = "data"
    ROOMS_FILE = os.path.join(DATA_DIR, "rooms.json")
    ENEMIES_FILE = os.path.join(DATA_DIR, "enemies.json")
    WEAPONS_FILE = os.path.join(DATA_DIR, "weapons.json")
    ARMOR_FILE = os.path.join(DATA_DIR, "armor.json")

    # Настройки игрока
    PLAYER_START_HEALTH = 100
    PLAYER_START_ATTACK = 10
    PLAYER_START_DEFENSE = 5

    # Настройки подземелья
    DUNGEON_SIZE = 3  # 3x3 комнаты
    START_ROOM = (0, 0)

    @classmethod
    def load_json(cls, filepath: str) -> Dict[str, Any]:
        """Загрузить JSON файл"""
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    @classmethod
    def save_json(cls, data: Dict[str, Any], filepath: str):
        """Сохранить данные в JSON файл"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
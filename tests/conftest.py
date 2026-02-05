import pytest
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Импортируем все необходимые классы
from game.dungeon import Dungeon, Enemy, Room
from game.items import Armor, Weapon
from game.player import Player
from tests.constants import (
    ARMOR_DEFENSE,
    ARMOR_NAME,
    ENEMY_ATTACK,
    ENEMY_DEFENSE,
    ENEMY_HEALTH,
    ENEMY_NAME,
    PLAYER_ATTACK,
    PLAYER_DEFENSE,
    PLAYER_HEALTH,
    PLAYER_NAME,
    WEAPON_DAMAGE,
    WEAPON_NAME,
)


@pytest.fixture
def sample_player():
    """Фикстура тестового игрока"""
    return Player(
        name=PLAYER_NAME,
        health=PLAYER_HEALTH,
        max_health=PLAYER_HEALTH,
        attack=PLAYER_ATTACK,
        defense=PLAYER_DEFENSE
    )


@pytest.fixture
def sample_enemy():
    """Фикстура тестового врага"""
    return Enemy(
        id="test_enemy",
        name=ENEMY_NAME,
        health=ENEMY_HEALTH,
        attack=ENEMY_ATTACK,
        defense=ENEMY_DEFENSE,
        description="Тестовый враг"
    )


@pytest.fixture
def sample_weapon():
    """Фикстура тестового оружия"""
    return Weapon(
        id="test_sword",
        name=WEAPON_NAME,
        damage=WEAPON_DAMAGE,
        description="Тестовое оружие"
    )


@pytest.fixture
def sample_armor():
    """Фикстура тестовой брони"""
    return Armor(
        id="test_armor",
        name=ARMOR_NAME,
        defense=ARMOR_DEFENSE,
        description="Тестовая броня"
    )


@pytest.fixture
def sample_room():
    """Фикстура тестовой комнаты"""
    return Room(
        id="test_room",
        name="Тестовая комната",
        description="Тестовая комната для отладки",
        directions={"север": "room2", "юг": "room3"},
        has_enemy=False,
        has_treasure=False
    )


@pytest.fixture
def simple_dungeon():
    """Простая фикстура для тестов Dungeon без загрузки из файлов"""
    dungeon = Dungeon.__new__(Dungeon)
    dungeon.rooms = {}
    dungeon.enemies = {}
    dungeon.current_room_id = None
    dungeon.item_loader = None

    # Создаем тестовую комнату
    room = Room(
        id="test_room",
        name="Тестовая комната",
        description="Тестовая комната для отладки",
        directions={"восток": "room2"},
        has_enemy=False,
        has_treasure=False
    )
    dungeon.rooms["test_room"] = room
    dungeon.current_room_id = "test_room"

    return dungeon
import pytest
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Импортируем все необходимые классы
from game.dungeon import Dungeon, Enemy, Room
from game.player import Player
from game.items import Weapon, Armor
from game.combat import CombatSystem
from game.controller import GameController


@pytest.fixture
def EnemyClass():
    """Фикстура для класса Enemy"""
    from game.dungeon import Enemy
    return Enemy


@pytest.fixture
def WeaponClass():
    """Фикстура для класса Weapon"""
    from game.items import Weapon
    return Weapon


@pytest.fixture
def ArmorClass():
    """Фикстура для класса Armor"""
    from game.items import Armor
    return Armor


@pytest.fixture
def GameControllerClass():
    """Фикстура для класса GameController"""
    from game.controller import GameController
    return GameController


@pytest.fixture
def sample_player():
    """Фикстура тестового игрока"""
    return Player(
        name="Тестовый игрок",
        health=100,
        max_health=100,
        attack=10,
        defense=5
    )


@pytest.fixture
def sample_enemy():
    """Фикстура тестового врага"""
    return Enemy(
        id="test_enemy",
        name="Тестовый враг",
        health=50,
        attack=8,
        defense=3,
        description="Тестовый враг"
    )


@pytest.fixture
def sample_weapon():
    """Фикстура тестового оружия"""
    return Weapon(
        id="test_sword",
        name="Тестовый меч",
        damage=10,
        description="Тестовое оружие"
    )


@pytest.fixture
def sample_armor():
    """Фикстура тестовой брони"""
    return Armor(
        id="test_armor",
        name="Тестовая броня",
        defense=5,
        description="Тестовая броня"
    )


@pytest.fixture
def sample_room():
    """Фикстура тестовой комнаты"""
    return Room(
        id="test_room",
        name="Тестовая комната",
        description="Тестовая комната для отладки",
        directions={"north": "room2", "south": "room3"},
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
        directions={"east": "room2"},
        has_enemy=False,
        has_treasure=False
    )
    dungeon.rooms["test_room"] = room
    dungeon.current_room_id = "test_room"

    return dungeon
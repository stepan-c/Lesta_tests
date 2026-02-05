import pytest
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.dungeon import Room
from game.combat import CombatSystem


class TestPlayer:
    """Тесты для класса игрока"""

    def test_player_creation(self, sample_player):
        """Тест создания игрока"""
        assert sample_player.name == "Тестовый игрок"
        assert sample_player.health == 100
        assert sample_player.max_health == 100
        assert sample_player.attack == 10
        assert sample_player.defense == 5
        assert sample_player.is_alive() == True

    def test_player_take_damage(self, sample_player):
        """Тест получения урона"""
        damage_taken = sample_player.take_damage(20)
        assert damage_taken == 15  # 20 - 5 защиты
        assert sample_player.health == 85
        assert sample_player.is_alive() == True

    def test_player_death(self, sample_player):
        """Тест смерти игрока"""
        sample_player.take_damage(200)
        assert sample_player.health == 0
        assert sample_player.is_alive() == False

    def test_player_heal(self, sample_player):
        """Тест лечения"""
        sample_player.health = 50
        healed = sample_player.heal(30)
        assert healed == 30
        assert sample_player.health == 80

    def test_player_heal_over_max(self, sample_player):
        """Тест лечения сверх максимума"""
        sample_player.health = 90
        healed = sample_player.heal(20)
        assert healed == 10
        assert sample_player.health == 100

    def test_player_equip_weapon(self, sample_player, sample_weapon):
        """Тест экипировки оружия"""
        sample_player.equip_weapon(sample_weapon)
        assert sample_player.weapon == sample_weapon
        assert sample_player.get_attack_power() == 20  # 10 + 10

    def test_player_equip_armor(self, sample_player, sample_armor):
        """Тест экипировки брони"""
        sample_player.equip_armor(sample_armor)
        assert sample_player.armor == sample_armor
        assert sample_player.get_defense_power() == 10  # 5 + 5

    def test_player_inventory(self, sample_player, sample_weapon):
        """Тест инвентаря"""
        sample_player.add_to_inventory("test_item", sample_weapon)
        assert "test_item" in sample_player.inventory
        assert sample_player.inventory["test_item"] == sample_weapon


class TestEnemy:
    """Тесты для класса врага"""

    def test_enemy_creation(self, sample_enemy):
        """Тест создания врага"""
        assert sample_enemy.name == "Тестовый враг"
        assert sample_enemy.health == 50
        assert sample_enemy.attack == 8
        assert sample_enemy.defense == 3
        assert sample_enemy.is_alive() == True

    def test_enemy_take_damage(self, sample_enemy):
        """Тест получения урона врагом"""
        damage_taken = sample_enemy.take_damage(10)
        assert damage_taken == 7  # 10 - 3 защиты
        assert sample_enemy.health == 43

    def test_enemy_death(self, sample_enemy):
        """Тест смерти врага"""
        sample_enemy.take_damage(100)
        assert sample_enemy.health == 0
        assert sample_enemy.is_alive() == False


class TestRoom:
    """Тесты для класса комнаты"""

    def test_room_creation(self, sample_room):
        """Тест создания комнаты"""
        assert sample_room.id == "test_room"
        assert sample_room.name == "Тестовая комната"
        assert "север" in sample_room.directions
        assert "юг" in sample_room.directions
        assert sample_room.visited == False

    def test_room_get_description(self, sample_room):
        """Тест получения описания комнаты"""
        description = sample_room.get_description()
        assert "Тестовая комната" in description
        assert "север" in description.lower()
        assert "юг" in description.lower()

    def test_room_with_enemy(self, sample_enemy):
        """Тест комнаты с врагом"""
        room = Room(
            id="enemy_room",
            name="Комната с врагом",
            description="Тест",
            directions={},
            has_enemy=True,
            enemy=sample_enemy
        )
        description = room.get_description()
        assert "Тестовый враг" in description


class TestDungeon:
    """Тесты для класса подземелья"""

    def test_dungeon_creation(self, simple_dungeon):
        """Тест создания подземелья"""
        assert simple_dungeon.current_room_id == "test_room"
        assert len(simple_dungeon.rooms) == 1

    def test_dungeon_move_valid(self, simple_dungeon):
        """Тест валидного перемещения"""
        # Добавляем вторую комнату
        room2 = Room(
            id="room2",
            name="Комната 2",
            description="Вторая комната",
            directions={"запад": "test_room"},
            has_enemy=False,
            has_treasure=False
        )
        simple_dungeon.rooms["room2"] = room2

        # Обновляем направления в первой комнате
        simple_dungeon.rooms["test_room"].directions = {"восток": "room2"}

        success, message = simple_dungeon.move("восток")
        assert success == True
        assert simple_dungeon.current_room_id == "room2"
        assert simple_dungeon.get_current_room().visited == True

    def test_dungeon_move_invalid(self, simple_dungeon):
        """Тест невалидного перемещения"""
        success, message = simple_dungeon.move("север")
        assert success == False
        assert "нельзя" in message.lower() or "не найдена" in message.lower()

    def test_dungeon_current_room(self, simple_dungeon):
        """Тест получения текущей комнаты"""
        room = simple_dungeon.get_current_room()
        assert room.id == "test_room"
        assert room.name == "Тестовая комната"

    def test_dungeon_has_enemy(self, simple_dungeon, sample_enemy):
        """Тест проверки наличия врага"""
        # В тестовой комнате нет врага
        assert simple_dungeon.has_enemy_in_current_room() == False

        # Добавляем врага в комнату
        simple_dungeon.rooms["test_room"].has_enemy = True
        simple_dungeon.rooms["test_room"].enemy = sample_enemy
        assert simple_dungeon.has_enemy_in_current_room() == True

    def test_dungeon_has_treasure(self, simple_dungeon, sample_weapon):
        """Тест проверки наличия сокровища"""
        # В тестовой комнате нет сокровища
        assert simple_dungeon.has_treasure_in_current_room() == False

        # Добавляем сокровище
        simple_dungeon.rooms["test_room"].has_treasure = True
        simple_dungeon.rooms["test_room"].treasure = {
            'type': 'weapon',
            'name': 'Test Sword',
            'item': sample_weapon
        }
        assert simple_dungeon.has_treasure_in_current_room() == True

    def test_dungeon_take_treasure(self, simple_dungeon, sample_weapon):
        """Тест взятия сокровища"""
        # Добавляем сокровище
        simple_dungeon.rooms["test_room"].has_treasure = True
        simple_dungeon.rooms["test_room"].treasure = {
            'type': 'weapon',
            'name': 'Test Sword',
            'item': sample_weapon
        }

        treasure = simple_dungeon.take_treasure()
        assert treasure is not None
        assert treasure['type'] == 'weapon'
        assert treasure['name'] == 'Test Sword'
        assert simple_dungeon.has_treasure_in_current_room() == False


class TestCombatSystem:
    """Тесты для системы боя"""

    def test_calculate_damage(self):
        """Тест расчета урона"""
        damage = CombatSystem.calculate_damage(20, 5)
        assert 11 <= damage <= 19  # 15 ±20%

    def test_instant_kill(self, sample_enemy):
        """Тест мгновенного убийства"""
        result = CombatSystem.instant_kill(sample_enemy)
        assert sample_enemy.health == 0
        assert not sample_enemy.is_alive()
        assert "повержен" in result.lower()

    def test_auto_combat_player_win(self, sample_player, sample_enemy):
        """Тест автобоя (победа игрока)"""
        # Делаем игрока сильнее для гарантированной победы
        sample_player.attack = 100
        sample_player.defense = 100

        player_won, log = CombatSystem.auto_combat(sample_player, sample_enemy)
        assert player_won == True
        assert sample_player.is_alive() == True
        assert sample_enemy.is_alive() == False
        assert "итог боя" in log.lower()

    def test_auto_combat_enemy_win(self, sample_player, sample_enemy):
        """Тест автобоя (победа врага)"""
        # Делаем врага сильнее для гарантированной победы
        sample_enemy.attack = 100
        sample_enemy.defense = 100

        player_won, log = CombatSystem.auto_combat(sample_player, sample_enemy)
        assert player_won == False
        assert sample_player.is_alive() == False
        assert sample_enemy.is_alive() == True


class TestGameController:
    """Тесты для контроллера игры"""

    def test_controller_creation(self, simple_dungeon, sample_player):
        """Тест создания контроллера"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        assert controller.dungeon == simple_dungeon
        assert controller.player == sample_player
        assert controller.game_over == False
        assert controller.victory == False

    def test_controller_look_around(self, simple_dungeon, sample_player):
        """Тест команды осмотреться"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("осмотреться")
        assert "тестовая комната" in result.lower()

    def test_controller_status(self, simple_dungeon, sample_player):
        """Тест команды статус"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("статус")
        assert "игрок" in result.lower()
        assert "здоровье" in result.lower()

    def test_controller_help(self, simple_dungeon, sample_player):
        """Тест команды помощь"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("помощь")
        assert "команды" in result.lower()
        assert "идти" in result.lower()

    def test_controller_move_valid(self, simple_dungeon, sample_player):
        """Тест валидного перемещения через контроллер"""
        from game.controller import GameController

        # Добавляем вторую комнату
        room2 = Room(
            id="room2",
            name="Комната 2",
            description="Вторая комната",
            directions={"запад": "test_room"},
            has_enemy=False,
            has_treasure=False
        )
        simple_dungeon.rooms["room2"] = room2
        simple_dungeon.rooms["test_room"].directions = {"восток": "room2"}

        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("идти восток")
        assert "перешел" in result.lower() or "перешли" in result.lower()

    def test_controller_move_invalid(self, simple_dungeon, sample_player):
        """Тест невалидного перемещения через контроллер"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("идти север")
        assert "нельзя" in result.lower() or "неверное" in result.lower()

    def test_controller_unknown_command(self, simple_dungeon, sample_player):
        """Тест неизвестной команды"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("неизвестная команда")
        assert "неизвестная" in result.lower()

    def test_controller_exit(self, simple_dungeon, sample_player):
        """Тест выхода из игры"""
        from game.controller import GameController
        controller = GameController(simple_dungeon, sample_player)
        result = controller.process_command("выход")
        assert controller.game_over == True
        assert "завершена" in result.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
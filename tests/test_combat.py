import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from game.combat import CombatSystem
from game.dungeon import Enemy
from tests.constants import ARMOR_DEFENSE, PLAYER_ATTACK, PLAYER_DEFENSE, WEAPON_DAMAGE


class TestCombatAdvanced:
    """Расширенные тесты системы боя"""

    def test_combat_damage_calculation_edge_cases(self):
        """Тест крайних случаев расчета урона"""
        # Атака меньше защиты (минимальный урон 1)
        damage = CombatSystem.calculate_damage(5, 10)
        assert damage >= 1, "Минимальный урон должен быть хотя бы 1"

        # Большая атака, маленькая защита
        damage = CombatSystem.calculate_damage(100, 1)
        assert damage > 50, "Урон при сильной атаке должен быть существенным"

    def test_combat_with_equipment(self, sample_player, sample_weapon, sample_armor, sample_enemy):
        """Тест боя с экипировкой"""
        sample_player.equip_weapon(sample_weapon)
        sample_player.equip_armor(sample_armor)

        player_won, log = CombatSystem.auto_combat(sample_player, sample_enemy)

        # Проверяем, что экипировка учитывается
        assert sample_player.get_attack_power() == PLAYER_ATTACK + WEAPON_DAMAGE, "Сила атаки не учитывает оружие"
        assert sample_player.get_defense_power() == PLAYER_DEFENSE + ARMOR_DEFENSE, "Сила защиты не учитывает броню"

        # Проверяем, что лог содержит нужную информацию
        assert "атакует" in log.lower(), "Лог боя должен содержать атаку"

    def test_multiple_combats(self, sample_player):
        """Тест нескольких последовательных боев"""
        # Создаем нескольких врагов
        enemies = [
            Enemy(id="e1", name="Враг 1", health=20, attack=5, defense=2, description="Тест"),
            Enemy(id="e2", name="Враг 2", health=20, attack=5, defense=2, description="Тест"),
            Enemy(id="e3", name="Враг 3", health=20, attack=5, defense=2, description="Тест"),
        ]

        for enemy in enemies:
            player_won, _ = CombatSystem.auto_combat(sample_player, enemy)
            # Восстанавливаем здоровье игрока между боями
            CombatSystem.auto_combat(sample_player, enemy)
            sample_player.heal(100)

        # Игрок должен выжить после всех боев
        assert sample_player.is_alive(), "Игрок должен выжить после последовательных боев"

    def test_combat_log_format(self, sample_player, sample_enemy):
        """Тест формата лога боя"""
        player_won, log = CombatSystem.auto_combat(sample_player, sample_enemy)

        # Проверяем структуру лога
        lines = log.split('\n')
        assert len(lines) >= 3, "Лог боя должен содержать начало, ход и итог"

        # Проверяем наличие ключевых фраз
        assert any("начинается бой" in line.lower() for line in lines), "Лог боя должен содержать начало"
        assert any("итог боя" in line.lower() for line in lines), "Лог боя должен содержать итог"
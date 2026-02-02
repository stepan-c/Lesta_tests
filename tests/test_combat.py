"""
Дополнительные тесты для системы боя
"""

import pytest
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.dungeon import Enemy
from game.combat import CombatSystem


class TestCombatAdvanced:
    """Расширенные тесты системы боя"""

    def test_combat_damage_calculation_edge_cases(self):
        """Тест крайних случаев расчета урона"""
        # Атака меньше защиты (минимальный урон 1)
        damage = CombatSystem.calculate_damage(5, 10)
        assert damage >= 1

        # Большая атака, маленькая защита
        damage = CombatSystem.calculate_damage(100, 1)
        assert damage > 50

    def test_combat_with_equipment(self, sample_player, sample_weapon, sample_armor, sample_enemy):
        """Тест боя с экипировкой"""
        sample_player.equip_weapon(sample_weapon)
        sample_player.equip_armor(sample_armor)

        player_won, log = CombatSystem.auto_combat(sample_player, sample_enemy)

        # Проверяем, что экипировка учитывается
        assert sample_player.get_attack_power() == 20  # 10 + 10
        assert sample_player.get_defense_power() == 10  # 5 + 5

        # Проверяем, что лог содержит нужную информацию
        assert "атакует" in log.lower()

    def test_multiple_combats(self, sample_player):
        """Тест нескольких последовательных боев"""
        # Создаем нескольких врагов
        enemies = [
            Enemy("e1", "Враг 1", 20, 5, 2, "Тест"),
            Enemy("e2", "Враг 2", 20, 5, 2, "Тест"),
            Enemy("e3", "Враг 3", 20, 5, 2, "Тест")
        ]

        for enemy in enemies:
            player_won, _ = CombatSystem.auto_combat(sample_player, enemy)
            # Восстанавливаем здоровье игрока между боями
            sample_player.heal(100)

        # Игрок должен выжить после всех боев
        assert sample_player.is_alive()

    def test_combat_log_format(self, sample_player, sample_enemy):
        """Тест формата лога боя"""
        player_won, log = CombatSystem.auto_combat(sample_player, sample_enemy)

        # Проверяем структуру лога
        lines = log.split('\n')
        assert len(lines) >= 3  # Начало боя, минимум один ход, итог

        # Проверяем наличие ключевых фраз
        assert any("начинается бой" in line.lower() for line in lines)
        assert any("итог боя" in line.lower() for line in lines)
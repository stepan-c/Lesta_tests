import random
from typing import Tuple, Optional
from .player import Player
from .dungeon import Enemy


class CombatSystem:
    """Система боя"""

    @staticmethod
    def calculate_damage(attacker_attack: int, defender_defense: int) -> int:
        """Рассчитать урон с учетом случайного фактора"""
        base_damage = max(1, attacker_attack - defender_defense)
        # Добавляем случайность ±20%
        variation = random.randint(-base_damage // 5, base_damage // 5)
        return max(1, base_damage + variation)

    @staticmethod
    def auto_combat(player: Player, enemy: Enemy) -> Tuple[bool, str]:
        """
        Автобой между игроком и противником
        Возвращает (победил ли игрок, лог боя)
        """
        log = []
        log.append(f"Начинается бой между {player.name} и {enemy.name}!")

        while player.is_alive() and enemy.is_alive():
            # Ход игрока
            player_damage = CombatSystem.calculate_damage(
                player.get_attack_power(),
                enemy.defense
            )
            actual_damage = enemy.take_damage(player_damage)
            log.append(f"{player.name} атакует {enemy.name} и наносит {actual_damage} урона!")

            if not enemy.is_alive():
                log.append(f"{enemy.name} повержен!")
                break

            # Ход противника
            enemy_damage = CombatSystem.calculate_damage(
                enemy.attack,
                player.get_defense_power()
            )
            actual_damage = player.take_damage(enemy_damage)
            log.append(f"{enemy.name} атакует {player.name} и наносит {actual_damage} урона!")

            if not player.is_alive():
                log.append(f"{player.name} пал в бою!")
                break

        player_won = player.is_alive()
        log.append(f"\nИтог боя: {'Победа!' if player_won else 'Поражение...'}")

        return player_won, "\n".join(log)

    @staticmethod
    def instant_kill(enemy: Enemy) -> str:
        """Мгновенное убийство врага (для задания без автобоя)"""
        enemy.health = 0
        return f"{enemy.name} мгновенно повержен!"
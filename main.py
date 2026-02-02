#!/usr/bin/env python3
"""
Главный файл игры - Текстовая RPG
"""

import sys
import os

# Добавляем путь к модулям игры
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import GameConfig
from game.dungeon import Dungeon
from game.player import Player
from game.controller import GameController


def main():
    """Главная функция игры"""
    print("=" * 50)
    print("        ТЕКСТОВАЯ RPG: ПОДЗЕМЕЛЬЕ УЖАСА")
    print("=" * 50)

    # Создаем игрока
    player_name = input("Введите имя вашего персонажа: ").strip()
    if not player_name:
        player_name = "Искатель приключений"

    player = Player(
        name=player_name,
        health=GameConfig.PLAYER_START_HEALTH,
        max_health=GameConfig.PLAYER_START_HEALTH,
        attack=GameConfig.PLAYER_START_ATTACK,
        defense=GameConfig.PLAYER_START_DEFENSE
    )

    # Загружаем подземелье
    try:
        dungeon = Dungeon(
            GameConfig.ROOMS_FILE,
            GameConfig.ENEMIES_FILE,
            GameConfig.WEAPONS_FILE,
            GameConfig.ARMOR_FILE
        )
    except FileNotFoundError as e:
        print(f"Ошибка загрузки данных: {e}")
        print("Убедитесь, что файлы данных находятся в папке data/")
        return

    # Создаем контроллер игры
    controller = GameController(dungeon, player)

    print(f"\nДобро пожаловать, {player.name}!")
    print("Ваша цель - добраться до тронного зала и победить тролля.")
    print("Введите 'помощь' для списка команд.\n")

    # Показываем начальную комнату
    print(dungeon.get_current_room().get_description())

    # Основной игровой цикл
    while not controller.game_over:
        try:
            command = input("\n> ").strip()

            if not command:
                continue

            result = controller.process_command(command)
            print(f"\n{result}")

            if controller.victory:
                print("\n" + "=" * 50)
                print("        ВЫ ПОБЕДИЛИ!")
                print("=" * 50)
                break

        except KeyboardInterrupt:
            print("\n\nИгра прервана.")
            break
        except Exception as e:
            print(f"\nПроизошла ошибка: {e}")

    print("\nСпасибо за игру!")


if __name__ == "__main__":
    main()
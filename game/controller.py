from typing import Optional
from .dungeon import Dungeon
from .player import Player
from .combat import CombatSystem


class GameController:
    """Контроллер игры"""

    def __init__(self, dungeon: Dungeon, player: Player):
        self.dungeon = dungeon
        self.player = player
        self.game_over = False
        self.victory = False

    def process_command(self, command: str) -> str:
        """Обработать команду игрока"""
        if self.game_over:
            return "Игра окончена. Начните новую игру."

        cmd_parts = command.lower().strip().split()
        if not cmd_parts:
            return "Введите команду"

        action = cmd_parts[0]

        if action == "идти":
            if len(cmd_parts) < 2:
                return "Укажите направление (север, юг, восток, запад)"
            return self.move(cmd_parts[1])

        elif action == "осмотреться":
            return self.look_around()

        elif action == "статус":
            return self.player.get_status()

        elif action == "атаковать":
            return self.attack()

        elif action == "взять":
            return self.take_treasure()

        elif action == "выход":
            self.game_over = True
            return "Игра завершена."

        elif action == "помощь":
            return self.help()

        else:
            return f"Неизвестная команда: {action}. Введите 'помощь' для списка команд."

    def move(self, direction: str) -> str:
        """Перемещение игрока"""
        direction_map = {
            "север": "north", "юг": "south",
            "восток": "east", "запад": "west"
        }

        if direction not in direction_map:
            return f"Неверное направление: {direction}"

        success, message = self.dungeon.move(direction_map[direction])
        if success:
            current_room = self.dungeon.get_current_room()
            return f"{message}\n\n{current_room.get_description()}"
        return message

    def look_around(self) -> str:
        """Осмотреться в текущей комнате"""
        room = self.dungeon.get_current_room()
        return room.get_description()

    def attack(self) -> str:
        """Атаковать врага"""
        if not self.dungeon.has_enemy_in_current_room():
            return "В этой комнате нет врагов."

        room = self.dungeon.get_current_room()
        enemy = room.enemy

        # Если враг уже мертв
        if not enemy.is_alive():
            return f"{enemy.name} уже повержен."

        # Автобой (задача со звездочкой)
        player_won, combat_log = CombatSystem.auto_combat(self.player, enemy)

        if not player_won:
            self.game_over = True
            return f"{combat_log}\n\nИгра окончена. Вы погибли."

        # Проверяем победу (если убили тролля в тронном зале)
        if enemy.id == "troll":
            self.victory = True
            self.game_over = True
            return f"{combat_log}\n\nПОБЕДА! Вы победили босса подземелья!"

        return combat_log

    def take_treasure(self) -> str:
        """Взять сокровище"""
        if not self.dungeon.has_treasure_in_current_room():
            return "В этой комнате нет сокровищ."

        treasure = self.dungeon.take_treasure()
        if treasure:
            item = treasure['item']

            if treasure['type'] == 'weapon':
                old_weapon = self.player.weapon
                self.player.equip_weapon(item)
                self.player.add_to_inventory(item.id, item)

                if old_weapon:
                    self.player.add_to_inventory(old_weapon.id, old_weapon)
                    return f"Вы взяли {item.name} и экипировали его. Старое оружие ({old_weapon.name}) помещено в инвентарь."
                return f"Вы взяли {item.name} и экипировали его."

            elif treasure['type'] == 'armor':
                old_armor = self.player.armor
                self.player.equip_armor(item)
                self.player.add_to_inventory(item.id, item)

                if old_armor:
                    self.player.add_to_inventory(old_armor.id, old_armor)
                    return f"Вы взяли {item.name} и экипировали его. Старая броня ({old_armor.name}) помещена в инвентарь."
                return f"Вы взяли {item.name} и экипировали его."

        return "Не удалось взять сокровище."

    def help(self) -> str:
        """Показать справку по командам"""
        return (
            "Доступные команды:\n"
            "  идти [направление] - переместиться (север, юг, восток, запад)\n"
            "  осмотреться - осмотреть текущую комнату\n"
            "  статус - показать статус игрока\n"
            "  атаковать - атаковать врага в комнате\n"
            "  взять - взять сокровище в комнате\n"
            "  помощь - показать эту справку\n"
            "  выход - выйти из игры"
        )
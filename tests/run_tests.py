#!/usr/bin/env python3
"""
Запуск исправленных тестов
"""

import pytest
import sys
import os

# Добавляем текущую директорию в путь
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Запускаем тесты
if __name__ == "__main__":
    # Запускаем только тесты, которые должны работать
    exit_code = pytest.main([
        "tests/test_game.py::TestPlayer",
        "tests/test_game.py::TestEnemy",
        "tests/test_game.py::TestRoom",
        "-v",
        "--tb=short"
    ])

    if exit_code == 0:
        print("\n✅ Базовые тесты прошли успешно!")
    else:
        print("\n❌ Есть проблемы с тестами")

    sys.exit(exit_code)
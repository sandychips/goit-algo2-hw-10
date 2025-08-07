"""
Лабораторна робота: "Алгоритмічна складність, наближені та рандомізовані алгоритми"

Автор: Andrii Stefanenko

Цей пакет містить рішення для завдань:
- Завдання 1: Порівняння рандомізованого та детермінованого QuickSort
- Завдання 2: Складання розкладу занять за допомогою жадібного алгоритму
"""

__version__ = "1.0.0"
__author__ = "Andrii Stefanenko"

from .task1_quicksort import main as run_task1
from .task2_schedule import main as run_task2

__all__ = ["run_task1", "run_task2"]

#!/usr/bin/env python3
"""
Скрипт для запуску всіх завдань лабораторної роботи

Автор: Andrii Stefanenko
Лабораторна: "Алгоритмічна складність, наближені та рандомізовані алгоритми"
"""

import sys
import subprocess
from pathlib import Path
import time


def print_header(title: str, symbol: str = "=", width: int = 70):
    """Друкує красиву шапку для розділів"""
    print("\n" + symbol * width)
    print(f"{title:^{width}}")
    print(symbol * width)


def run_task(task_name: str, task_module: str) -> bool:
    """
    Запускає окреме завдання
    
    Args:
        task_name: Назва завдання для виводу
        task_module: Модуль для запуску
        
    Returns:
        True якщо завдання виконано успішно
    """
    print_header(f"🚀 {task_name}", "=", 70)
    print(f"Запуск модулю: {task_module}")
    print()
    
    try:
        start_time = time.time()
        result = subprocess.run([sys.executable, "-m", task_module], 
                               check=True, capture_output=False)
        end_time = time.time()
        
        execution_time = end_time - start_time
        print(f"\n✅ {task_name} виконано успішно!")
        print(f"⏱️ Час виконання: {execution_time:.2f} секунд")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Помилка при виконанні {task_name}")
        print(f"Код помилки: {e.returncode}")
        return False
        
    except FileNotFoundError:
        print(f"\n❌ Не знайдено модуль: {task_module}")
        print("Перевірте чи правильно встановлено проект")
        return False
        
    except Exception as e:
        print(f"\n❌ Неочікувана помилка: {e}")
        return False


def check_environment():
    """Перевіряє чи середовище налаштовано правильно"""
    print_header("🔍 Перевірка середовища", "-", 70)
    
    # Перевіряємо Python версію
    python_version = sys.version_info
    print(f"🐍 Python версія: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 8):
        print("⚠️ Рекомендується Python 3.8 або новіший")
    else:
        print("✅ Python версія відповідає вимогам")
    
    # Перевіряємо наявність модулів
    required_modules = ["matplotlib", "numpy"]
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} встановлено")
        except ImportError:
            print(f"❌ {module} не знайдено")
            missing_modules.append(module)
    
    # Перевіряємо структуру проекту
    required_files = ["src/task1_quicksort.py", "src/task2_schedule.py", "src/__init__.py"]
    missing_files = []
    
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path} знайдено")
        else:
            print(f"❌ {file_path} не знайдено")
            missing_files.append(file_path)
    
    # Створюємо папку results якщо її немає
    results_dir = Path("results")
    if not results_dir.exists():
        results_dir.mkdir()
        print("📁 Створено папку results/")
    else:
        print("✅ Папка results/ існує")
    
    if missing_modules:
        print(f"\n⚠️ Відсутні модулі: {', '.join(missing_modules)}")
        print("Встановіть їх командою: poetry install або pip install matplotlib numpy")
        return False
    
    if missing_files:
        print(f"\n⚠️ Відсутні файли: {', '.join(missing_files)}")
        return False
    
    print("\n✅ Середовище налаштовано правильно!")
    return True


def show_results_summary():
    """Показує підсумок збережених результатів"""
    print_header("📊 Підсумок результатів", "-", 70)
    
    results_dir = Path("results")
    
    if not results_dir.exists():
        print("📁 Папка з результатами ще не створена")
        return
    
    result_files = [
        ("task1_results.json", "🔢 QuickSort аналіз"),
        ("task2_results.json", "📅 Розклад занять"),
        ("quicksort_performance_comparison.png", "📈 Графік QuickSort"),
        ("schedule_optimization_analysis.png", "📊 Графік розкладу")
    ]
    
    print("🗂️ Знайдені файли результатів:")
    
    for filename, description in result_files:
        file_path = results_dir / filename
        if file_path.exists():
            file_size = file_path.stat().st_size
            print(f"   ✅ {description}: {filename} ({file_size:,} байт)")
        else:
            print(f"   ⏳ {description}: {filename} (буде створено)")
    
    print(f"\n📁 Всі результати зберігаються в: {results_dir.absolute()}")


def main():
    """Головна функція запуску всієї лабораторної роботи"""
    print_header("🎯 Лабораторна робота", "=", 70)
    print("«Алгоритмічна складність, наближені та рандомізовані алгоритми»")
    print("Автор: Andrii Stefanenko")
    print()
    
    # Перевіряємо середовище
    if not check_environment():
        print("\n❌ Середовище не готове для запуску")
        print("Виправте проблеми та спробуйте знову")
        return
    
    # Показуємо поточний стан результатів
    show_results_summary()
    
    # Запитуємо чи продовжувати
    print("\n" + "="*70)
    try:
        response = input("🚀 Запустити всі завдання? (y/N): ").strip().lower()
        if response not in ['y', 'yes', 'так', 'т']:
            print("⏸️ Виконання скасовано користувачем")
            return
    except KeyboardInterrupt:
        print("\n⏸️ Виконання перервано користувачем")
        return
    
    # Список завдань для виконання
    tasks = [
        ("ЗАВДАННЯ 1: Порівняння алгоритмів QuickSort", "src.task1_quicksort"),
        ("ЗАВДАННЯ 2: Оптимізація розкладу занять", "src.task2_schedule")
    ]
    
    successful_tasks = []
    failed_tasks = []
    total_start_time = time.time()
    
    # Виконуємо завдання по черзі
    for task_name, task_module in tasks:
        success = run_task(task_name, task_module)
        
        if success:
            successful_tasks.append(task_name)
        else:
            failed_tasks.append(task_name)
        
        # Пауза між завданнями
        if task_name != tasks[-1][0]:  # Не робимо паузу після останнього завдання
            print("\n" + "-" * 70)
            print("⏸️ Пауза 2 секунди між завданнями...")
            time.sleep(2)
    
    # Підсумок виконання
    total_end_time = time.time()
    total_execution_time = total_end_time - total_start_time
    
    print_header("🏁 Підсумок виконання", "=", 70)
    
    print(f"✅ Успішно виконано завдань: {len(successful_tasks)}/{len(tasks)}")
    for task in successful_tasks:
        print(f"   • {task}")
    
    if failed_tasks:
        print(f"\n❌ Не вдалося виконати завдань: {len(failed_tasks)}")
        for task in failed_tasks:
            print(f"   • {task}")
    
    print(f"\n⏱️ Загальний час виконання: {total_execution_time:.2f} секунд")
    
    # Показуємо фінальні результати
    show_results_summary()
    
    if len(successful_tasks) == len(tasks):
        print("\n🎉 Всі завдання виконано успішно!")
        print("📁 Перевірте папку 'results/' для перегляду результатів")
    else:
        print(f"\n⚠️ Виконано {len(successful_tasks)} з {len(tasks)} завдань")
        print("Перевірте помилки вище та повторіть спробу")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏸️ Виконання перервано користувачем")
        print("👋 До побачення!")
    except Exception as e:
        print(f"\n❌ Критична помилка: {e}")
        print("Будь ласка, повідомте про цю помилку")
        raise
    
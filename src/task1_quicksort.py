"""
Завдання 1: Порівняння рандомізованого та детермінованого QuickSort

Автор: Andrii Stefanenko
Лабораторна робота: "Алгоритмічна складність, наближені та рандомізовані алгоритми"
"""

import random
import time
import json
from pathlib import Path
from datetime import datetime
from typing import List, Tuple
import matplotlib.pyplot as plt
import numpy as np


def randomized_quick_sort(arr: List[int]) -> List[int]:
    """
    Рандомізований QuickSort - опорний елемент обирається випадково
    
    Args:
        arr: Список чисел для сортування
        
    Returns:
        Відсортований список
    """
    if len(arr) <= 1:
        return arr
    
    pivot_index = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_index]
    
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    
    return randomized_quick_sort(less) + equal + randomized_quick_sort(greater)


def deterministic_quick_sort(arr: List[int]) -> List[int]:
    """
    Детермінований QuickSort - опорний елемент завжди перший
    
    Args:
        arr: Список чисел для сортування
        
    Returns:
        Відсортований список
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[0]
    
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    
    return deterministic_quick_sort(less) + equal + deterministic_quick_sort(greater)


def generate_test_array(size: int) -> List[int]:
    """Генерує масив випадкових цілих чисел заданого розміру"""
    return [random.randint(1, 100000) for _ in range(size)]


def measure_execution_time(sort_func, arr: List[int], iterations: int = 5) -> float:
    """
    Вимірює середній час виконання функції сортування
    
    Args:
        sort_func: Функція сортування
        arr: Масив для сортування
        iterations: Кількість повторень
        
    Returns:
        Середній час виконання в секундах
    """
    total_time = 0
    
    for _ in range(iterations):
        arr_copy = arr.copy()
        start_time = time.perf_counter()
        sort_func(arr_copy)
        end_time = time.perf_counter()
        total_time += (end_time - start_time)
    
    return total_time / iterations


def run_performance_comparison() -> dict:
    """
    Проводить порівняльний аналіз продуктивності алгоритмів
    
    Returns:
        Словник з результатами тестування
    """
    sizes = [10_000, 50_000, 100_000, 500_000]
    results = {
        'sizes': sizes,
        'randomized_times': [],
        'deterministic_times': [],
        'test_timestamp': datetime.now().isoformat(),
        'iterations': 5,
        'random_seed': 42
    }
    
    print("🚀 Порівняння рандомізованого та детермінованого QuickSort")
    print("=" * 65)
    print(f"📊 Параметри тестування:")
    print(f"   • Розміри масивів: {', '.join(map(str, sizes))}")
    print(f"   • Повторень на кожний тест: {results['iterations']}")
    print(f"   • Random seed: {results['random_seed']}")
    print()
    
    for size in sizes:
        print(f"📈 Тестування масиву розміром {size:,} елементів...")
        
        # Генеруємо тестовий масив
        test_array = generate_test_array(size)
        
        # Вимірюємо час для рандомізованого QuickSort
        rand_time = measure_execution_time(randomized_quick_sort, test_array)
        results['randomized_times'].append(rand_time)
        
        # Вимірюємо час для детермінованого QuickSort
        det_time = measure_execution_time(deterministic_quick_sort, test_array)
        results['deterministic_times'].append(det_time)
        
        # Обчислюємо різницю
        diff_percent = ((det_time - rand_time) / rand_time) * 100 if rand_time > 0 else 0
        
        print(f"   ⚡ Рандомізований: {rand_time:.4f} сек")
        print(f"   ⚡ Детермінований:  {det_time:.4f} сек")
        print(f"   📊 Різниця: {diff_percent:+.2f}%")
        print()
    
    return results


def create_visualization(results: dict) -> str:
    """
    Створює графік порівняння алгоритмів
    
    Args:
        results: Результати тестування
        
    Returns:
        Шлях до збереженого файлу графіка
    """
    plt.figure(figsize=(12, 8))
    plt.style.use('default')
    
    sizes = results['sizes']
    rand_times = results['randomized_times']
    det_times = results['deterministic_times']
    
    # Побудова графіків з покращеним дизайном
    plt.plot(sizes, rand_times, 'o-', linewidth=3, markersize=8, 
             color='#2E86AB', label='Рандомізований QuickSort')
    plt.plot(sizes, det_times, 's-', linewidth=3, markersize=8, 
             color='#A23B72', label='Детермінований QuickSort')
    
    # Налаштування графіка
    plt.xlabel('Розмір масиву', fontsize=14, fontweight='bold')
    plt.ylabel('Час виконання (секунди)', fontsize=14, fontweight='bold')
    plt.title('Порівняння продуктивності алгоритмів QuickSort', 
              fontsize=16, fontweight='bold', pad=20)
    
    # Сітка та стиль
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.legend(fontsize=12, framealpha=0.9)
    
    # Форматування осей
    plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x/1000)}K'))
    plt.ticklabel_format(style='plain', axis='x')
    
    plt.tight_layout()
    
    # Збереження графіка
    results_dir = Path('results')
    results_dir.mkdir(exist_ok=True)
    
    chart_path = results_dir / 'quicksort_performance_comparison.png'
    plt.savefig(chart_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    return str(chart_path)


def analyze_results(results: dict) -> dict:
    """
    Проводить детальний аналіз результатів
    
    Args:
        results: Результати тестування
        
    Returns:
        Словник з аналітичними висновками
    """
    rand_times = results['randomized_times']
    det_times = results['deterministic_times']
    sizes = results['sizes']
    
    # Статистичні обчислення
    avg_rand = np.mean(rand_times)
    avg_det = np.mean(det_times)
    
    analysis = {
        'average_randomized': avg_rand,
        'average_deterministic': avg_det,
        'total_difference_percent': ((avg_det - avg_rand) / avg_rand) * 100,
        'complexity_analysis': {},
        'recommendations': []
    }
    
    # Аналіз складності - перевіряємо чи відповідає O(n log n)
    for i in range(1, len(sizes)):
        expected_ratio = (sizes[i] * np.log2(sizes[i])) / (sizes[i-1] * np.log2(sizes[i-1]))
        actual_rand_ratio = rand_times[i] / rand_times[i-1]
        actual_det_ratio = det_times[i] / det_times[i-1]
        
        analysis['complexity_analysis'][f'size_{sizes[i]}'] = {
            'expected_ratio': expected_ratio,
            'randomized_ratio': actual_rand_ratio,
            'deterministic_ratio': actual_det_ratio
        }
    
    # Формування рекомендацій
    if avg_rand < avg_det:
        analysis['faster_algorithm'] = 'randomized'
        analysis['recommendations'].append(
            "Рандомізований QuickSort показав кращу продуктивність у середньому"
        )
    else:
        analysis['faster_algorithm'] = 'deterministic'
        analysis['recommendations'].append(
            "Детермінований QuickSort показав кращу продуктивність у середньому"
        )
    
    analysis['recommendations'].extend([
        "Рандомізований QuickSort більш стійкий до патологічних випадків",
        "Детермінований QuickSort може деградувати до O(n²) на відсортованих даних",
        "Для критичних систем рекомендується використовувати рандомізований варіант"
    ])
    
    return analysis


def print_detailed_analysis(results: dict, analysis: dict):
    """Виводить детальний аналіз результатів"""
    print("\n" + "="*65)
    print("📋 ДЕТАЛЬНИЙ АНАЛІЗ РЕЗУЛЬТАТІВ")
    print("="*65)
    
    # Таблиця результатів
    print("\n📊 ТАБЛИЦЯ РЕЗУЛЬТАТІВ:")
    print("-" * 65)
    print(f"{'Розмір':<12} {'Рандомізований':<15} {'Детермінований':<15} {'Різниця %':<12}")
    print("-" * 65)
    
    for i, size in enumerate(results['sizes']):
        rand_time = results['randomized_times'][i]
        det_time = results['deterministic_times'][i]
        diff = ((det_time - rand_time) / rand_time) * 100
        
        print(f"{size:,d}".ljust(12) + 
              f"{rand_time:.4f}".ljust(15) + 
              f"{det_time:.4f}".ljust(15) + 
              f"{diff:+.2f}%".ljust(12))
    
    # Статистичний аналіз
    print(f"\n📈 СТАТИСТИЧНИЙ АНАЛІЗ:")
    print(f"   • Середній час рандомізованого: {analysis['average_randomized']:.4f} сек")
    print(f"   • Середній час детермінованого:  {analysis['average_deterministic']:.4f} сек")
    print(f"   • Загальна різниця: {analysis['total_difference_percent']:+.2f}%")
    
    faster = "рандомізований" if analysis['faster_algorithm'] == 'randomized' else "детермінований"
    print(f"   • Швидший алгоритм: {faster} QuickSort")
    
    # Аналіз складності
    print(f"\n🔍 АНАЛІЗ АЛГОРИТМІЧНОЇ СКЛАДНОСТІ:")
    print("   Відповідність теоретичній складності O(n log n):")
    
    for size_key, ratios in analysis['complexity_analysis'].items():
        size = size_key.replace('size_', '')
        expected = ratios['expected_ratio']
        rand_actual = ratios['randomized_ratio']
        det_actual = ratios['deterministic_ratio']
        
        print(f"   • {size}: Очікувано {expected:.2f}x, "
              f"Рандомізований {rand_actual:.2f}x, "
              f"Детермінований {det_actual:.2f}x")
    
    # Рекомендації
    print(f"\n💡 ПРАКТИЧНІ РЕКОМЕНДАЦІЇ:")
    for i, recommendation in enumerate(analysis['recommendations'], 1):
        print(f"   {i}. {recommendation}")


def save_results(results: dict, analysis: dict, chart_path: str):
    """Зберігає результати у файли"""
    results_dir = Path('results')
    results_dir.mkdir(exist_ok=True)
    
    # Об'єднуємо всі дані
    full_data = {
        'test_results': results,
        'analysis': analysis,
        'chart_path': chart_path,
        'metadata': {
            'task': 'QuickSort Comparison',
            'author': 'Andrii Stefanenko',
            'lab_work': 'Алгоритмічна складність, наближені та рандомізовані алгоритми'
        }
    }
    
    # Зберігаємо у JSON
    json_path = results_dir / 'task1_results.json'
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(full_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 Результати збережено:")
    print(f"   • JSON дані: {json_path}")
    print(f"   • Графік: {chart_path}")


def verify_algorithms():
    """Перевіряє правильність роботи алгоритмів"""
    print("🔍 Перевірка коректності алгоритмів...")
    
    test_cases = [
        [],  # порожній масив
        [42],  # один елемент
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3],  # з дублікатами
        [1, 2, 3, 4, 5],  # вже відсортований
        [5, 4, 3, 2, 1],  # зворотньо відсортований
    ]
    
    all_passed = True
    
    for i, test_array in enumerate(test_cases):
        expected = sorted(test_array)
        
        # Тестуємо рандомізований
        result_rand = randomized_quick_sort(test_array.copy())
        rand_correct = result_rand == expected
        
        # Тестуємо детермінований  
        result_det = deterministic_quick_sort(test_array.copy())
        det_correct = result_det == expected
        
        status_rand = "✅" if rand_correct else "❌"
        status_det = "✅" if det_correct else "❌"
        
        print(f"   Тест {i+1}: {status_rand} Рандомізований, {status_det} Детермінований")
        
        if not (rand_correct and det_correct):
            all_passed = False
    
    if all_passed:
        print("✅ Всі тести пройдено успішно!\n")
    else:
        print("❌ Деякі тести не пройдено!\n")
    
    return all_passed


def main():
    """Головна функція для запуску завдання 1"""
    print("🎯 ЗАВДАННЯ 1: Порівняння алгоритмів QuickSort")
    print("Автор: Andrii Stefanenko")
    print("Лабораторна: «Алгоритмічна складність, наближені та рандомізовані алгоритми»")
    print()
    
    # Встановлюємо seed для відтворюваності
    random.seed(42)
    
    # Перевіряємо правильність алгоритмів
    if not verify_algorithms():
        print("❌ Помилки в алгоритмах! Зупиняємо виконання.")
        return
    
    # Проводимо тестування продуктивності
    results = run_performance_comparison()
    
    # Створюємо візуалізацію
    chart_path = create_visualization(results)
    
    # Аналізуємо результати
    analysis = analyze_results(results)
    
    # Виводимо детальний аналіз
    print_detailed_analysis(results, analysis)
    
    # Зберігаємо результати
    save_results(results, analysis, chart_path)
    
    print("\n🎉 Завдання 1 виконано успішно!")


if __name__ == "__main__":
    main()

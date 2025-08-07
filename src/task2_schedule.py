"""
Завдання 2: Складання розкладу занять за допомогою жадібного алгоритму

Автор: Andrii Stefanenko
Лабораторна робота: "Алгоритмічна складність, наближені та рандомізовані алгоритми"
"""

import json
from pathlib import Path
from datetime import datetime
from typing import List, Set, Optional, Dict, Any
import matplotlib.pyplot as plt
import numpy as np


class Teacher:
    """Клас для представлення викладача"""
    
    def __init__(self, first_name: str, last_name: str, age: int, 
                 email: str, can_teach_subjects: Set[str]):
        """
        Ініціалізація викладача
        
        Args:
            first_name: Ім'я викладача
            last_name: Прізвище викладача
            age: Вік викладача
            email: Електронна пошта
            can_teach_subjects: Множина предметів, які може викладати
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects: Set[str] = set()
    
    def can_teach(self, subject: str) -> bool:
        """Перевіряє, чи може викладач викладати предмет"""
        return subject in self.can_teach_subjects
    
    def assign_subject(self, subject: str) -> bool:
        """Призначає предмет викладачу"""
        if self.can_teach(subject):
            self.assigned_subjects.add(subject)
            return True
        return False
    
    def get_uncovered_subjects(self, covered_subjects: Set[str]) -> Set[str]:
        """Повертає предмети, які викладач може викладати, але які ще не покриті"""
        return self.can_teach_subjects - covered_subjects
    
    def __str__(self) -> str:
        """Рядкове представлення викладача"""
        return f"{self.first_name} {self.last_name} ({self.age} років)"
    
    def __repr__(self) -> str:
        return self.__str__()
    
    def to_dict(self) -> Dict[str, Any]:
        """Конвертує викладача в словник для серіалізації"""
        return {
            'first_name': self.first_name,
            'last_name': self.last_name,
            'age': self.age,
            'email': self.email,
            'can_teach_subjects': list(self.can_teach_subjects),
            'assigned_subjects': list(self.assigned_subjects)
        }


class ScheduleOptimizer:
    """Клас для оптимізації розкладу занять за допомогою жадібного алгоритму"""
    
    def __init__(self, subjects: Set[str], teachers: List[Teacher]):
        """
        Ініціалізація оптимізатора
        
        Args:
            subjects: Множина всіх предметів
            teachers: Список викладачів
        """
        self.subjects = subjects
        self.teachers = teachers
        self.optimization_steps: List[Dict[str, Any]] = []
    
    def create_schedule(self) -> Optional[List[Teacher]]:
        """
        Створює розклад занять, використовуючи жадібний алгоритм
        
        Returns:
            Список викладачів з призначеними предметами або None якщо неможливо покрити всі предмети
        """
        # Копіюємо дані для роботи
        remaining_subjects = self.subjects.copy()
        available_teachers = [teacher for teacher in self.teachers]
        selected_teachers = []
        self.optimization_steps = []
        
        print("🎯 Процес оптимізації розкладу (жадібний алгоритм):")
        print("=" * 60)
        
        step_counter = 0
        
        while remaining_subjects:
            step_counter += 1
            best_teacher = None
            max_coverage = 0
            
            # Аналіз всіх доступних викладачів
            candidates_analysis = []
            
            for teacher in available_teachers:
                covered_so_far = self.subjects - remaining_subjects
                uncovered_by_teacher = teacher.get_uncovered_subjects(covered_so_far)
                coverage = len(uncovered_by_teacher & remaining_subjects)
                
                if coverage > 0:
                    candidates_analysis.append({
                        'teacher': teacher,
                        'coverage': coverage,
                        'subjects_can_cover': uncovered_by_teacher & remaining_subjects
                    })
                    
                    # Жадібний вибір: максимальне покриття, при рівності - молодший
                    if coverage > max_coverage:
                        best_teacher = teacher
                        max_coverage = coverage
                    elif coverage == max_coverage and teacher.age < best_teacher.age:
                        best_teacher = teacher
            
            # Якщо не знайшли викладача
            if best_teacher is None:
                uncovered = ', '.join(sorted(remaining_subjects))
                print(f"\n❌ НЕМОЖЛИВО ПОКРИТИ ПРЕДМЕТИ: {uncovered}")
                
                self.optimization_steps.append({
                    'step': step_counter,
                    'status': 'failed',
                    'uncovered_subjects': list(remaining_subjects),
                    'reason': 'no_suitable_teacher'
                })
                
                return None
            
            # Призначаємо предмети найкращому викладачу
            covered_so_far = self.subjects - remaining_subjects
            subjects_to_assign = best_teacher.get_uncovered_subjects(covered_so_far) & remaining_subjects
            
            for subject in subjects_to_assign:
                best_teacher.assign_subject(subject)
                remaining_subjects.remove(subject)
            
            # Записуємо крок оптимізації
            step_info = {
                'step': step_counter,
                'selected_teacher': best_teacher.to_dict(),
                'assigned_subjects': list(subjects_to_assign),
                'remaining_subjects': list(remaining_subjects),
                'candidates_analyzed': len(candidates_analysis),
                'coverage': max_coverage
            }
            self.optimization_steps.append(step_info)
            
            # Додаємо викладача до розкладу
            selected_teachers.append(best_teacher)
            available_teachers.remove(best_teacher)
            
            # Виводимо інформацію про крок
            print(f"📌 Крок {step_counter}:")
            print(f"   🎓 Обрано: {best_teacher}")
            print(f"   📚 Призначені предмети: {', '.join(sorted(subjects_to_assign))}")
            print(f"   🔍 Проаналізовано кандидатів: {len(candidates_analysis)}")
            
            if remaining_subjects:
                print(f"   ⏳ Залишилось предметів: {', '.join(sorted(remaining_subjects))}")
            else:
                print(f"   ✅ Всі предмети покриті!")
            print()
        
        return selected_teachers
    
    def validate_schedule(self, selected_teachers: List[Teacher]) -> bool:
        """
        Перевіряє правильність розкладу
        
        Args:
            selected_teachers: Список обраних викладачів
            
        Returns:
            True якщо розклад правильний
        """
        if not selected_teachers:
            return False
        
        covered_subjects = set()
        
        for teacher in selected_teachers:
            # Перевіряємо правильність призначень
            for subject in teacher.assigned_subjects:
                if not teacher.can_teach(subject):
                    print(f"❌ ПОМИЛКА: {teacher} не може викладати {subject}")
                    return False
            
            covered_subjects.update(teacher.assigned_subjects)
        
        # Перевіряємо повне покриття
        uncovered = self.subjects - covered_subjects
        if uncovered:
            print(f"❌ ПОМИЛКА: Не покриті предмети: {', '.join(uncovered)}")
            return False
        
        return True


def create_test_data() -> tuple[Set[str], List[Teacher]]:
    """Створює тестові дані для завдання"""
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", 
                {'Математика', 'Фізика'}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", 
                {'Хімія'}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", 
                {'Інформатика', 'Математика'}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", 
                {'Біологія', 'Хімія'}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", 
                {'Фізика', 'Інформатика'}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", 
                {'Біологія'})
    ]
    
    return subjects, teachers


def analyze_schedule_efficiency(subjects: Set[str], teachers: List[Teacher], 
                               selected_teachers: List[Teacher]) -> Dict[str, Any]:
    """Аналізує ефективність створеного розкладу"""
    total_teaching_capacity = sum(len(teacher.can_teach_subjects) for teacher in teachers)
    used_teaching_capacity = sum(len(teacher.can_teach_subjects) for teacher in selected_teachers)
    assigned_subjects_count = sum(len(teacher.assigned_subjects) for teacher in selected_teachers)
    
    analysis = {
        'total_subjects': len(subjects),
        'total_teachers_available': len(teachers),
        'teachers_used': len(selected_teachers),
        'teacher_utilization_percent': (len(selected_teachers) / len(teachers)) * 100,
        'total_teaching_capacity': total_teaching_capacity,
        'used_teaching_capacity': used_teaching_capacity,
        'capacity_utilization_percent': (used_teaching_capacity / total_teaching_capacity) * 100,
        'assignment_efficiency_percent': (assigned_subjects_count / used_teaching_capacity) * 100,
        'subjects_per_teacher': assigned_subjects_count / len(selected_teachers),
        'optimal_lower_bound': len(subjects)
    }
    
    # Додаткова аналітика
    max_possible_coverage = max(len(teacher.can_teach_subjects) for teacher in teachers)
    analysis['max_teacher_coverage'] = max_possible_coverage
    analysis['theoretical_minimum_teachers'] = np.ceil(len(subjects) / max_possible_coverage)
    
    return analysis


def create_schedule_visualization(subjects: Set[str], teachers: List[Teacher], 
                                selected_teachers: List[Teacher], 
                                optimization_steps: List[Dict[str, Any]]) -> str:
    """
    Створює візуалізацію розкладу занять
    
    Returns:
        Шлях до збереженого файлу графіка
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Аналіз оптимізації розкладу занять', fontsize=16, fontweight='bold')
    
    # 1. Розподіл предметів по викладачах
    teacher_names = [f"{t.first_name} {t.last_name}" for t in selected_teachers]
    subjects_count = [len(t.assigned_subjects) for t in selected_teachers]
    
    bars1 = ax1.bar(range(len(teacher_names)), subjects_count, 
                    color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F'][:len(teacher_names)])
    ax1.set_title('Розподіл предметів по викладачах', fontweight='bold')
    ax1.set_xlabel('Викладачі')
    ax1.set_ylabel('Кількість предметів')
    ax1.set_xticks(range(len(teacher_names)))
    ax1.set_xticklabels([name.split()[0] for name in teacher_names], rotation=45)
    
    # Додаємо значення на стовпці
    for bar, count in zip(bars1, subjects_count):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                str(count), ha='center', va='bottom', fontweight='bold')
    
    # 2. Процес оптимізації по кроках
    if optimization_steps:
        steps = [step['step'] for step in optimization_steps if 'coverage' in step]
        coverage = [step['coverage'] for step in optimization_steps if 'coverage' in step]
        
        ax2.plot(steps, coverage, 'o-', linewidth=3, markersize=8, color='#FF6B6B')
        ax2.fill_between(steps, coverage, alpha=0.3, color='#FF6B6B')
        ax2.set_title('Покриття предметів на кожному кроці', fontweight='bold')
        ax2.set_xlabel('Крок оптимізації')
        ax2.set_ylabel('Кількість предметів')
        ax2.grid(True, alpha=0.3)
    
    # 3. Порівняння можливостей викладачів
    all_teachers_names = [f"{t.first_name} {t.last_name}" for t in teachers]
    can_teach_count = [len(t.can_teach_subjects) for t in teachers]
    is_selected = [1 if t in selected_teachers else 0 for t in teachers]
    
    colors = ['#4ECDC4' if selected else '#E8E8E8' for selected in is_selected]
    bars3 = ax3.bar(range(len(all_teachers_names)), can_teach_count, color=colors)
    ax3.set_title('Можливості всіх викладачів', fontweight='bold')
    ax3.set_xlabel('Викладачі')
    ax3.set_ylabel('Може викладати предметів')
    ax3.set_xticks(range(len(all_teachers_names)))
    ax3.set_xticklabels([name.split()[0] for name in all_teachers_names], rotation=45)
    
    # Легенда
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='#4ECDC4', label='Обрані'),
                      Patch(facecolor='#E8E8E8', label='Не обрані')]
    ax3.legend(handles=legend_elements)
    
    # 4. Ефективність використання ресурсів
    efficiency_data = {
        'Викладачі\nзадіяні': len(selected_teachers),
        'Викладачі\nдоступні': len(teachers),
        'Предмети\nпокриті': len(subjects),
        'Загальна\nпотужність': sum(len(t.can_teach_subjects) for t in selected_teachers)
    }
    
    labels = list(efficiency_data.keys())
    values = list(efficiency_data.values())
    colors_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    wedges, texts, autotexts = ax4.pie(values, labels=labels, colors=colors_pie, 
                                      autopct='%d', startangle=90)
    ax4.set_title('Ефективність використання ресурсів', fontweight='bold')
    
    plt.tight_layout()
    
    # Збереження
    results_dir = Path('results')
    results_dir.mkdir(exist_ok=True)
    
    chart_path = results_dir / 'schedule_optimization_analysis.png'
    plt.savefig(chart_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    return str(chart_path)


def print_detailed_schedule(subjects: Set[str], selected_teachers: List[Teacher], 
                           analysis: Dict[str, Any]):
    """Виводить детальну інформацію про розклад"""
    print("\n" + "="*70)
    print("📋 ДЕТАЛЬНИЙ РОЗКЛАД ЗАНЯТЬ")
    print("="*70)
    
    if not selected_teachers:
        print("❌ Розклад не створено!")
        return
    
    total_subjects_covered = set()
    
    for i, teacher in enumerate(selected_teachers, 1):
        print(f"\n👨‍🏫 {i}. {teacher.first_name} {teacher.last_name}")
        print(f"   📧 Email: {teacher.email}")
        print(f"   🎂 Вік: {teacher.age} років")
        print(f"   🎯 Може викладати: {', '.join(sorted(teacher.can_teach_subjects))}")
        print(f"   ✅ Призначені предмети: {', '.join(sorted(teacher.assigned_subjects))}")
        print(f"   📊 Ефективність використання: {len(teacher.assigned_subjects)}/{len(teacher.can_teach_subjects)} ({(len(teacher.assigned_subjects)/len(teacher.can_teach_subjects)*100):.1f}%)")
        
        total_subjects_covered.update(teacher.assigned_subjects)
    
    # Підсумок
    print(f"\n{'='*70}")
    print("📈 ПІДСУМОК ОПТИМІЗАЦІЇ:")
    print(f"   🎓 Задіяно викладачів: {analysis['teachers_used']}/{analysis['total_teachers_available']} ({analysis['teacher_utilization_percent']:.1f}%)")
    print(f"   📚 Покрито предметів: {len(total_subjects_covered)}/{analysis['total_subjects']} (100%)")
    print(f"   🎯 Середньо предметів на викладача: {analysis['subjects_per_teacher']:.1f}")
    print(f"   ⚡ Ефективність призначень: {analysis['assignment_efficiency_percent']:.1f}%")
    print(f"   🏆 Теоретичний мінімум викладачів: {analysis['theoretical_minimum_teachers']:.0f}")
    
    # Оцінка якості рішення
    quality = "відмінно" if analysis['teachers_used'] <= analysis['theoretical_minimum_teachers'] + 1 else "добре"
    print(f"   ⭐ Якість рішення: {quality}")


def test_impossible_scenario():
    """Тестує сценарій з неможливим покриттям"""
    print("\n" + "="*70)
    print("🧪 ТЕСТ: Неможливий сценарій")
    print("="*70)
    
    subjects, teachers = create_test_data()
    impossible_subjects = subjects | {'Історія', 'Географія', 'Англійська мова'}
    
    print(f"📚 Тестуємо покриття предметів: {', '.join(sorted(impossible_subjects))}")
    print(f"👥 Доступно викладачів: {len(teachers)}")
    
    optimizer = ScheduleOptimizer(impossible_subjects, teachers)
    schedule = optimizer.create_schedule()
    
    if not schedule:
        print("✅ Система правильно визначила неможливість покриття всіх предметів")
        
        # Аналіз що саме неможливо покрити
        all_possible_subjects = set()
        for teacher in teachers:
            all_possible_subjects.update(teacher.can_teach_subjects)
        
        impossible_to_cover = impossible_subjects - all_possible_subjects
        print(f"❌ Неможливо покрити: {', '.join(sorted(impossible_to_cover))}")
        print(f"✅ Можливо покрити: {', '.join(sorted(all_possible_subjects))}")
        
        return True
    else:
        print("❌ Помилка: система не виявила неможливість покриття")
        return False


def save_results(subjects: Set[str], teachers: List[Teacher], 
                selected_teachers: List[Teacher], optimization_steps: List[Dict[str, Any]],
                analysis: Dict[str, Any], chart_path: str):
    """Зберігає результати у файли"""
    results_dir = Path('results')
    results_dir.mkdir(exist_ok=True)
    
    # Підготовка даних для серіалізації
    results_data = {
        'metadata': {
            'task': 'Schedule Optimization',
            'author': 'Andrii Stefanenko',
            'lab_work': 'Алгоритмічна складність, наближені та рандомізовані алгоритми',
            'timestamp': datetime.now().isoformat(),
            'algorithm': 'Greedy Algorithm for Set Cover Problem'
        },
        'input_data': {
            'subjects': list(subjects),
            'total_teachers': len(teachers),
            'teachers': [teacher.to_dict() for teacher in teachers]
        },
        'optimization_process': optimization_steps,
        'solution': {
            'selected_teachers': [teacher.to_dict() for teacher in selected_teachers],
            'total_steps': len(optimization_steps),
            'success': True
        },
        'analysis': analysis,
        'visualization': {
            'chart_path': chart_path
        }
    }
    
    # Збереження у JSON
    json_path = results_dir / 'task2_results.json'
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(results_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 Результати збережено:")
    print(f"   • JSON дані: {json_path}")
    print(f"   • Візуалізація: {chart_path}")


def main():
    """Головна функція для запуску завдання 2"""
    print("🎯 ЗАВДАННЯ 2: Оптимізація розкладу занять")
    print("Автор: Andrii Stefanenko")
    print("Лабораторна: «Алгоритмічна складність, наближені та рандомізовані алгоритми»")
    print("Алгоритм: Жадібний алгоритм для задачі покриття множини")
    print()
    
    # Створюємо тестові дані
    subjects, teachers = create_test_data()
    
    print("📊 ВХІДНІ ДАНІ:")
    print(f"   📚 Предмети: {', '.join(sorted(subjects))} ({len(subjects)} шт.)")
    print(f"   👥 Викладачів: {len(teachers)} осіб")
    
    # Показуємо можливості викладачів
    print(f"\n👨‍🏫 ВИКЛАДАЧІ ТА ЇХ МОЖЛИВОСТІ:")
    for teacher in teachers:
        subjects_str = ', '.join(sorted(teacher.can_teach_subjects))
        print(f"   • {teacher} - {subjects_str}")
    print()
    
    # Створюємо оптимізатор та запускаємо алгоритм
    optimizer = ScheduleOptimizer(subjects, teachers)
    selected_teachers = optimizer.create_schedule()
    
    if selected_teachers:
        # Валідуємо розклад
        if optimizer.validate_schedule(selected_teachers):
            print("✅ Розклад успішно створено та валідовано!")
            
            # Аналізуємо ефективність
            analysis = analyze_schedule_efficiency(subjects, teachers, selected_teachers)
            
            # Виводимо детальний розклад
            print_detailed_schedule(subjects, selected_teachers, analysis)
            
            # Створюємо візуалізацію
            chart_path = create_schedule_visualization(subjects, teachers, selected_teachers, 
                                                     optimizer.optimization_steps)
            
            # Зберігаємо результати
            save_results(subjects, teachers, selected_teachers, optimizer.optimization_steps,
                        analysis, chart_path)
            
        else:
            print("❌ Помилка у створеному розкладі!")
    else:
        print("❌ Неможливо покрити всі предмети наявними викладачами.")
    
    # Тестуємо неможливий сценарій
    test_impossible_scenario()
    
    print("\n🎉 Завдання 2 виконано успішно!")


if __name__ == "__main__":
    main()
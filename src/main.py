import time
from src.constants import SORT_FUNCS, FIB_AND_FACT_FUNCS, TEST_CASES_FUNCS, STACK_ACTIONS
from src.stack_struct import Stack

"""ддобавить задачку на стек и сортировки и загрузку бенмарков в json
    """


def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    test_arr: list = []
    info()
    expr = input("Выберите действие ")
    while expr != 'exit':
        try:

            if expr in SORT_FUNCS:
                if not test_arr:
                    print(
                        "Лучше сгенерируйте тестовый массив, чтобы потом его отсортировать")
                else:
                    if expr == 'quick_sort' or expr == 'bubble_sort':
                        answer = input(
                            "Хотите ли вы ввести ключ для сортировки массива? (y/n)")
                        if answer == 'y':
                            key = input(
                                "Введите ключ сортировки в формате key = lambda x:expr(x) :")
                            if 'os' in key:
                                raise SystemError("Недопустимая команда")
                            time.sleep(2)
                            print("отсортированный массив:")
                            time.sleep(2)
                            # опасно, стоит ли делать?
                            print(SORT_FUNCS[expr](
                                test_arr, key=eval(key.split('=')[-1])))
                        else:
                            time.sleep(2)
                            print("отсортированный массив:")
                            time.sleep(2)
                            print(SORT_FUNCS[expr](
                                test_arr))
                    else:
                        time.sleep(2)
                        print("отсортированный массив:")
                        time.sleep(2)
                        print(SORT_FUNCS[expr](
                            test_arr))

            elif expr in FIB_AND_FACT_FUNCS:
                print(FIB_AND_FACT_FUNCS[expr](
                    int(input("Введите целое число n, для которого вы хотите получить значение функции: "))))
            elif expr in TEST_CASES_FUNCS:
                print("Сигнатура функции:\n")
                print(TEST_CASES_FUNCS[expr].__doc__)
                time.sleep(3)
                args_input = input(
                    "\n Введите аргументы функции через пробел (seed не нужно указывать): ")
                args: list[int] = [int(i) for i in args_input.split()]
                test_arr = TEST_CASES_FUNCS[expr](*args)
                print("Тестовый массив :", test_arr[:100])
            elif expr == 'check_stack':
                check_stack()
            else:
                print('Неверный выбор')
        except Exception as e:
            print(e)

        info()
        expr = input("Выберите действие ")


def info():
    """показывает информацию о пользовательских возможностях
    """
    print('=' * 40)
    time.sleep(3)
    print("сортировки:\n")
    for name in SORT_FUNCS:
        print(name)
    print()

    print("Факториал и последовательность Фибоначчи:\n")
    for name in FIB_AND_FACT_FUNCS:
        print(name)
    print()

    print("Генераторы тест кейсов для сортировок:\n")
    for name in TEST_CASES_FUNCS:
        print(name)
    print()
    print('=' * 40)
    time.sleep(3)
    print("действия со стеком: check_stack\n")
    print("Введите 'exit' чтобы выйти из программы")


def check_stack():
    """функция, которая позволяет пользователю взаимодействовать со стеком"""
    stack = Stack()
    print('=' * 40)
    print("""
    действия со стеком:
          - push: добавления элемента в стек
          - pop: удаление элемента с верхушки стека
          - is_empty: проверка пустой ли стек
          - peek: возвращает элемент с верхушки стека
          - len: возвращает длину стека
          - min: возвращает минимальный элемент стека
          """)
    print('=' * 40)
    answer = input("Выберите действие: ")

    print("(введите 'back' чтобы вернуться в главное меню)")
    while answer != 'back':
        try:
            action = answer.strip()
            if action == 'push':
                value = input("Введите число для добавления в стек: ")
                try:
                    if '.' in value:
                        num = float(value)
                    else:
                        num = int(value)
                except ValueError:
                    print("Неверный формат числа. Попробуйте снова.")
                    answer = input("Выберите действие: ")
                    continue
                STACK_ACTIONS['push'](stack, num)
                print(f"Добавлено: {num}")

            elif action in ('pop', 'peek', 'min'):
                result = STACK_ACTIONS[action](stack)
                print(f"{action}: {result}")

            elif action == 'is_empty':
                result = STACK_ACTIONS['is_empty'](stack)
                print(f"is_empty: {result}")

            elif action == 'len':
                result = STACK_ACTIONS['len'](stack)
                print(f"len: {result}")
            else:
                print(
                    "Неверное действие. Доступные: push, pop, is_empty, peek, len, min, show, back")
        except Exception as e:
            print(f'Ошибка:{e}')

        finally:
            answer = input("Выберите действие: ")


if __name__ == "__main__":
    main()

import time
import timeit
from functools import wraps
import json
from typing import Callable


def timeit_once(func: Callable, *args, **kwargs) -> float:
    """функция, которая измеряет время выполнения другой функции func

    Args:
        func (Callable): ссылка на функцию, время выполнения которой хотим измерить

    Returns:
        float: время работы функции
    """
    return timeit.timeit(func(*args, **kwargs), number=1)


def benchmark_sorts(arrays: dict[str, list], algos: dict[str,
                    Callable]) -> dict[str, dict[str, float]]:
    """функция для составления отчета по выполнению алгоритмов сортировки над разными массивами

    Args:
        arrays (dict[str, list]): словарь массивов для сортировки
        algos (dict[str, callable]): словарь алгоритмов сортировки

    Returns:
        dict[str, dict[str, float]]: отчет в виде словаря
    """

    results: dict[str, dict[str, float]] = {}

    for array_name, array in arrays.items():
        results[array_name] = {}

        for algo_name, algo_func in algos.items():
            results[array_name][algo_name] = timeit_once(algo_func, array)

    return results


def measure_time_decor(func: Callable):
    """декоратор для функции func, который измеряет время работы алгоритма
        результат работы алгоритма сохраняется в json файл
        в нем отражены:
        - название алгоритма-функции
        - длина массива
        - время сортировки

    Args:
        func (Callable): алгоритм, время работы которого хотим измерить

    Returns:
        _type_: _description_
    """
    setattr(measure_time_decor, 'active', False)

    @wraps(func)
    def wrapper(*args, **kwargs):
        if measure_time_decor.active:
            return func(*args, **kwargs)

        measure_time_decor.active = True
        try:
            json_filename = './sorts_report.json'
            start_time = time.perf_counter()
            sorted_lst = func(*args, **kwargs)
            end_time = time.perf_counter()
            d_time = end_time - start_time

            try:
                with open(json_filename, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    if len(data) > 100:
                        data = []
            except FileNotFoundError:
                data = []

            result = {'sort_algo': func.__name__,
                      'array_len': len(args[0]),
                      'sorting_time': d_time}
            data.append(result)

            with open(json_filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4)

            return sorted_lst
        finally:
            measure_time_decor.active = False
    return wrapper

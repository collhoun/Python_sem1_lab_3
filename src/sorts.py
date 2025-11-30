from typing import Callable
from src.benchmarks import measure_time_decor


@measure_time_decor
def bubble_sort(lst: list[int | float], *, key: Callable | None = None) -> list[int | float]:
    """алгоритм пузырьковой сортировки

    Args:
        lst (list[int]): список целых чисел, который надо отсортировать
        key (Callable | None): ключ по которому сортируется массив

    Returns:
        list[int]: отсортированный список
    """
    if not lst:
        return []

    lst_to_sort = lst.copy()
    len_of_lst = len(lst_to_sort)
    if key is None:
        key = lambda x: x

    for i in range(len_of_lst - 1):
        for j in range(0, len_of_lst - i - 1):
            key_j = key(lst_to_sort[j])
            key_j1 = key(lst_to_sort[j + 1])

            to_swap = key_j1 < key_j

            if to_swap:
                lst_to_sort[j], lst_to_sort[j +
                                            1] = lst_to_sort[j + 1], lst_to_sort[j]

    return lst_to_sort


@measure_time_decor
def quick_sort(lst: list[int], *, key: Callable | None = None) -> list[int]:
    """алгоритм быстрой сортировки

    Args:
        lst (list[int]): список чисел для сортировки
        key (Callable | None): ключ по которому сортируется массив

    Returns:
        list[int]: отсортированный список
    """
    if not lst:
        return []
    if len(lst) <= 1:
        return lst

    if key is None:
        key = lambda x: x

    base_elem: int = lst[len(lst) // 2]
    base_key = key(base_elem)

    left: list[int] = []
    mid: list[int] = []
    right: list[int] = []
    for i in lst:
        key_i = key(i)
        if key_i < base_key:
            left.append(i)
        elif key_i == base_key:
            mid.append(i)
        else:
            right.append(i)
    return quick_sort(left, key=key) + mid + quick_sort(right, key=key)


@measure_time_decor
def counting_sort(lst: list[int]) -> list[int]:
    """алгоритм сортировки подсчетом

    Args:
        lst (list[int]): список целых чисел

    Raises:
        TypeError: ошибка если есть число не типа int

    Returns:
        list[int]: отсортированный список
    """

    if len(lst) <= 1:
        return lst.copy()

    if not all(isinstance(i, int) for i in lst):
        raise TypeError("Неверный тип данных")

    result: list[int] = []
    min_num: int = min(lst)
    max_num: int = max(lst)
    len_counts: int = max_num - min_num + 1
    counts: list[int] = [0] * len_counts
    for elem in lst:
        index = elem - min_num
        counts[index] += 1

    for ind, value in enumerate(counts):
        num = ind + min_num
        result.extend([num] * value)
    return result


@measure_time_decor
def radix_sort(lst: list[int], base: int = 10) -> list[int]:
    """алгоритм сортировки по рязрядам каждого числа
        алгоритм работает с целыми числами

    Args:
        lst (list[int]): список чисел для сортировки
        base (int, optional): система счисления в которой записаны числа. Defaults to 10.

    Raises:
        TypeError: ошибка если есть число не типа int

    Returns:
        list[int]: отсортированный список
    """
    if len(lst) <= 1:
        return lst.copy()

    if not all(isinstance(i, int) for i in lst):
        raise TypeError("Неверный тип данных")
    negativies: list[int] = [abs(i) for i in lst if i < 0]
    non_negativies: list[int] = [i for i in lst if i >= 0]

    if non_negativies:
        non_negativies = radix_sort_positivies(non_negativies, base)

    if negativies:
        negativies = radix_sort_positivies(negativies, base)
        negativies = [-i for i in reversed(negativies)]

    return negativies + non_negativies


def radix_sort_positivies(lst: list[int], base: int = 10) -> list[int]:
    """алгоритм сортировки по разрядам каждого числа
        алгоритм корректно работает только с неотрицательными  числами !!!

    Args:
        lst (list[int]): список для сортирвки
        base (int, optional): система счисления в которой записаны числа. Defaults to 10.

    Returns:
        list[int]: отсортированный список
    """
    if len(lst) <= 1:
        return lst.copy()
    lst_to_sort: list[int] = lst.copy()
    max_len: int = max(len(str(i)) for i in lst)

    for pow in range(max_len):

        buckets: list[list[int]] = [[] for _ in range(base)]

        for number in lst_to_sort:
            digit = (number // base**pow) % base
            buckets[digit].append(number)

        lst_to_sort = []
        for bucket in buckets:
            lst_to_sort.extend(bucket)
    return lst_to_sort


@measure_time_decor
def bucket_sort(lst: list[float], buckets: int | None = None) -> list[float]:
    """алгоритм сортировки массива при разбиении его частей с помощью нормализации  на корзины

    Args:
        lst (list[float]): список чисел для сортировки
        buckets (int | None, optional): количество корзин. Defaults to None.

    Returns:
        list[float]: отсортированный список
    """
    if not lst:
        return []
    result = []
    if buckets is None:
        buckets = len(lst)
    buckets_list: list = [[] for _ in range(buckets)]

    min_value: float = min(lst)
    max_value: float = max(lst)

    if max_value == min_value:
        return lst.copy()  # все элементы одинаковы

    shifted_lst: list = [i - min_value for i in lst]

    for value in shifted_lst:
        normolize_value = value / (max_value - min_value)
        bucket_ind = min(int(buckets * normolize_value), buckets - 1)
        buckets_list[bucket_ind].append(value + min_value)
    for bucket in buckets_list:
        if bucket:
            result.extend(quick_sort(bucket))
    return result


@measure_time_decor
def heap_sort(lst: list[int]) -> list[int]:
    """алгоритм пирамидальной сортировки

    Args:
        lst (list[int]): список чисел для сортировки

    Returns:
        list[int]: отсортированный список
    """
    lst_to_sort = lst.copy()
    n = len(lst_to_sort)
    # Начинаем с последнего нелистового узла (n//2 - 1)
    for i in range(n // 2 - 1, -1, -1):
        heapify(lst_to_sort, n, i)

    for i in range(n - 1, 0, -1):
        lst_to_sort[0], lst_to_sort[i] = lst_to_sort[i], lst_to_sort[0]
        heapify(lst_to_sort, i, 0)

    return lst_to_sort


def heapify(lst: list, n: int, i: int):
    """вспомогательная функция для heap_sort
        встанавливает свойство max-heap для поддерева с корнем в индексе i

    Args:
        lst (list[int]): список чисел для сортировки
        n (int): длина списка
        i (int): индекс корня поддерева
    Returns:
        None: изменяет список на месте
    """
    largest = i  # наибольший элемент как корень
    left = 2 * i + 1  # Левый потомок
    right = 2 * i + 2  # Правый потомок

    if left < n and lst[left] > lst[largest]:
        largest = left

    if right < n and lst[right] > lst[largest]:
        largest = right

    # если наибольший элемент не корень
    if largest != i:
        lst[i], lst[largest] = lst[largest], lst[i]
        heapify(lst, n, largest)

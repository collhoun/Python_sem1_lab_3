import random


def rand_int_array(n: int, low: int, high: int, *,
                   distinct=False, seed=None) -> list[int]:
    """генерация случайно выбранных целых чисел в массив

    Args:
        n (int):  кол-во чисел
        low (int): нижняя граница
        high (int): верхняя граница
        distinct (bool): уникальность элементов
        seed: сид генерации


    Raises:
        ValueError: ошибка если количество чисел больше указанного диапазона и при том нужно сгенерировать уникальные
        ValueError: ошибка если неккоректное количество элементов массива
        ValueError: ошибка если low> high
    Returns:
        list[int]: список рандомных чисел
    """

    if n < 0:
        raise ValueError("Неккоректное количество элементов массива")

    if low > high:
        raise ValueError("low должно быть <= high")

    if seed is not None:
        random.seed(seed)
    rng = random.Random(seed)

    if distinct:
        if n > high - low + 1:
            raise ValueError(
                "Недостаточно чисел для генерации уникального массива")
        else:
            return rng.sample(range(low, high), n)
    return [rng.randint(low, high) for _ in range(n)]


def nearly_sorted(n: int, swaps: int, *, seed=None) -> list[int]:
    """генерирует почти отсортированный массив

    Args:
        n (int): количество элементов массива
        swaps (int): колиечство перестановок
        seed (_type_, optional): сид. Defaults to None.

    Raises:
        ValueError: ошибка если неккоректное количество элементов массива

    Returns:
        list[int]: почти отсортированный массив
    """

    if n < 0:
        raise ValueError("Неккоректное количество элементов массива")

    if seed is not None:
        random.seed(seed)
    rng = random.Random(seed)
    array = [i for i in range(-n // 2, n * 2)]

    for i in range(swaps):
        i, j = rng.randint(-n // 2, n * 2), rng.randint(-n // 2, n * 2)
        array[i], array[j] = array[j], array[i]

    return array


def many_duplicates(n: int, k_unique=5, *, seed=None) -> list[int]:
    """возвращает массив с большим количеством дубликатов

    Args:
        n (int): кол-во элементов массива
        k_unique (int, optional): колиечство уникальных элементов. Defaults to 5.
        seed (_type_, optional): сид. Defaults to None.

    Raises:
        ValueError: Неккоректное количество элементов массива
        ValueError: n не может быть < k_unique

    Returns:
        list[int]: _description_
    """

    if n < 0:
        raise ValueError("Неккоректное количество элементов массива")
    if n < k_unique:
        raise ValueError(
            f"Невозможно создать {k_unique} уникальных чисел из {n} чисел")

    if seed is not None:
        random.seed(seed)
    rng = random.Random(seed)
    unique_values = [
        rng.randint(-n // 2, 2 * n)
        for _ in range(k_unique)
    ]
    return [rng.choice(unique_values) for _ in range(n)]


def reverse_sorted(n: int) -> list[int]:
    """возвращает отсортированный в обратном порядке массив

    Args:
        n (int): кол-во элементов в массиве

    Raises:
        ValueError: ошибка, если n<0

    Returns:
        list[int]: отсортированный в обратном порядке массив
    """
    if n < 0:
        raise ValueError("Неккоректное количество элементов массива")
    return [i for i in range(n - 1, -1, -1)]


def rand_float_array(n: int, low=0.0, high=1.0, *, seed=None) -> list[float]:
    """генерация случайно выбранных вещественных чисел в массив

    Args:
        n (int):  кол-во чисел
        low (float): нижняя граница
        high (float): верхняя граница
        seed: сид генерации
    Raises:
        ValueError: ошибка если неккоректное количество элементов массива
    Returns:
        list[float]: список рандомных чисел
    """

    if n < 0:
        raise ValueError("Неккоректное количество элементов массива")

    if seed is not None:
        random.seed(seed)
    rng = random.Random(seed)
    return [rng.uniform(low, high) for _ in range(n)]

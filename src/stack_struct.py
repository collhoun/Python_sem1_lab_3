from src.exceptions import EmptyStackError


class Stack:

    def __init__(self) -> None:
        self.__stack: list = []
        self.__stack_of_min: list = []

    def push(self, x: int | float) -> None:
        """добавление элемента в стек
        кроме того добавляем в стек минимумов каждый новый элемент <= текущего минимума

        Args:
            x (int): добавляемый элемент
        """
        self.__stack.append(x)
        if not self.__stack_of_min or self.__stack_of_min[-1] >= x:
            self.__stack_of_min.append(x)

    def pop(self) -> int:
        """удаляет элемент на вершине стека

        Raises:
            EmptyStackError: ошибка, если стек пуст

        Returns:
            int: удаленный элемент
        """
        if self.is_empty():
            raise EmptyStackError("Ошибка: пустой стек")
        popped_value = self.__stack.pop()
        if popped_value == self.__stack_of_min[-1]:
            self.__stack_of_min.pop()
        return popped_value

    def is_empty(self) -> bool:
        """проверяет пустой ли стек

        Returns:
            bool: True если стек пустой, False иначе
        """
        return len(self.__stack) == 0

    def peek(self) -> int:
        """возвращает верхний элемент стека без его удаления.

        Raises:
            EmptyStackError: ошибка если стек пустой

        Returns:
            int: верхний элемент стека
        """
        if self.is_empty():
            raise EmptyStackError("Ошибка: пустой стек")
        return self.__stack[-1]

    def __len__(self) -> int:
        """возвращает длину стека

        Returns:
            int: количество элементов в стеке
        """
        return len(self.__stack)

    def min(self) -> int:
        """возвращает минимальный элемент в стеке

        Raises:
            EmptyStackError: ошибка если стек пустой

        Returns:
            int: минимальный элемент стека
        """
        if self.is_empty():
            raise EmptyStackError("Ошибка: пустой стек")
        return self.__stack_of_min[-1]

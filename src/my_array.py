from src.array import Array


class MyArray(Array):
    """
    Implementação concreta do TAD Array.
    """

    def __init__(self) -> None:
        self.data: list[int] = []
        self._size = 0
        self._cap = 1

    def append(self, value: int) -> None:
        if self.data == []:
            self.data = [0]

        if self._size == self._cap:
            new_data = [0] * (self._cap * 2)

            for i in range(self.__len__()):
                new_data[i] = self.data[i]

            self.data = new_data
            self._cap *= 2

        self.data[self.__len__()] = value
        self._size += 1

    def get(self, index: int) -> int:
        return self.__getitem__(index)

    def set(self, index: int, value: int) -> None:
        self.__setitem__(index, value)

    def remove(self, value: int) -> None:
        if value not in self.data:
            raise ValueError

        target = 0
        for i in range(self.__len__()):
            if self.data[i] == value:
                target = i
                break

        for i in range(target, self.__len__() - 1):
            self.data[i] = self.data[i+1]

        self._size -= 1

    def insert(self, index: int, value: int) -> None:
        if self._size == self._cap:
            new_data = [0] * (self._cap * 2)

            for i in range(self.__len__()):
                new_data[i] = self.data[i]

            self.data = new_data
            self._cap *= 2

        for i in range(self.__len__(), index, -1):
            self.data[i] = self.data[i-1]

        self.data[index] = value
        self._size += 1

    def __len__(self) -> int:
        return self._size

    def __getitem__(self, index: int) -> int:
        if index < 0:
            index += self.__len__()

        if index >= self.__len__():
            raise IndexError

        return self.data[index]

    def __setitem__(self, index: int, value: int) -> None:
        if index < 0:
            index += self.__len__()

        if index >= self.__len__():
            raise IndexError

        self.data[index] = value

    def __repr__(self) -> str:
        arr_str: str = "["

        for i in range(self.__len__()):
            if i == self.__len__() - 1:
                arr_str += f"{self.__getitem__(i)}"
                break
            arr_str += f"{self.__getitem__(i)}, "

        return arr_str + ']'

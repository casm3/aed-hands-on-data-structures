from src.array import Array


class MyArray(Array):
    """
    Implementação concreta do TAD Array.
    """

    def __init__(self) -> None:
        self.data: list[int] = []

    def append(self, value: int) -> None:
        self.data.append(value)

    def get(self, index: int) -> int:
        if 0 <= index < len(self.data):
            return self.data[index]
        raise IndexError("Índice fora de alcance")

    def set(self, index: int, value: int) -> None:
        if 0 <= index < len(self.data):
            self.data[index] = value
        else:
            raise IndexError("Índice fora de alcance")

    def remove(self, value: int) -> None:
        if value in self.data:
            self.data.remove(value)
        else:
            raise ValueError("Valor não encontrado")

    def insert(self, index: int, value: int) -> None:
        if 0 <= index <= len(self.data):
            self.data.insert(index, value)
        else:
            raise IndexError("Índice fora de alcance")

    def __len__(self) -> int:
        return len(self.data)

    def __getitem__(self, index: int) -> int:
        return self.get(index)

    def __setitem__(self, index: int, value: int) -> None:
        self.set(index, value)

    def __repr__(self) -> str:
        return str(self.data)

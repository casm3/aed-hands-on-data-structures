from src.array import Array


class MyArray(Array):

    def __init__(self):
        self.data = []

    def append(self, value: int) -> None:
        self.data.append(value)

    def get(self, index: int) -> int:
        return self.data[index]

    def set(self, index: int, value: int) -> None:
        self.data[index] = value

    def remove(self, value: int) -> None:
        if value in self.data:
            self.data.remove(value)
        else:
            raise ValueError("Valor não encontrado")

    def insert(self, index: int, value: int) -> None:
        if index < 0 or index > len(self.data):
            raise IndexError("Índice inválido")
        self.data.insert(index, value)

    def __len__(self) -> int:
        return len(self.data)

    def __getitem__(self, index: int) -> int:
        return self.data[index]

    def __setitem__(self, index: int, value: int) -> None:
        self.data[index] = value

    def __repr__(self) -> str:
        return str(self.data)

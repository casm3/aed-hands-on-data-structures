class MyArray:
    def __init__(self):
        self.data = []

    def append(self, value: int) -> None:
        self.data.append(value)

    def get(self, index: int) -> int:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of range")
        return self.data[index]

    def set(self, index: int, value: int) -> None:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of range")
        self.data[index] = value

    def remove(self, value: int) -> None:
        if value in self.data:
            self.data.remove(value)
        else:
            raise ValueError("Value not found")

    def insert(self, index: int, value: int) -> None:
        if index < 0 or index > len(self.data):
            raise IndexError("Index out of range")
        self.data.insert(index, value)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        return self.get(index)

    def __setitem__(self, index, value):
        self.set(index, value)

    def __repr__(self):
        return str(self.data)
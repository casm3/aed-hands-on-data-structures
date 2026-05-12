class MyArray:
    def __init__(self):
        self.data = []

    def append(self, value):
        self.data.append(value)

    def get(self, index):
        return self.data[index]

    def set(self, index, value):
        self.data[index] = value

    def remove(self, value):
        self.data.remove(value)

    def insert(self, index, value):
        if index < 0 or index > len(self.data):
            raise IndexError("Índice inválido")

        self.data.insert(index, value)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value

    def __repr__(self):
        return str(self.data)

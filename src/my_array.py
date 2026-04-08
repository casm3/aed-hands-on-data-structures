from src.array import Array


class MyArray(Array):


    def __init__(self, capacidade: int = 5) -> None:
        self.data: list[int] = [None] * capacidade
        self._size = 0
        self.capacidade = capacidade

    def append(self, value: int) -> None:
        if self._size >= self.capacidade:
            raise Exception("Array cheio")
            
        self.data[self._size] = value
        self._size += 1

    def get(self, index: int) -> int:
        if index < self._size:
            return self.data[index] 
        else:
            raise IndexError

    def set(self, index: int, value: int) -> None:
        if index >= self._size or index < 0:
            raise IndexError
        else:
            self.data[index] = value

    def remove(self, value: int) -> None:
        for i in range (0, self._size):
            if self.data[i] == value:
                for j in range (i, self._size - 1):
                    self.data[j] = self.data[j+1]
                self._size -= 1
                self.data[self._size ] = None
                return
                        
        raise ValueError
    
    def insert(self, index: int, value: int) -> None:
        if index > self._size or index < 0:
            raise IndexError
        else:
            for i in range(self._size, index, -1):
                self.data[i] = self.data[i-1]
            self.data[index] = value
            self._size += 1

    def __len__(self) -> int:
        return self._size
        

    def __getitem__(self, index: int) -> int:
        return self.get(index)

    def __setitem__(self, index: int, value: int) -> None:
        self.set(index, value)

    def __repr__(self) -> str:
        saida = "["
        for i in range (0, self._size):
            saida += f"{self.data[i]}"
            if i < self._size - 1:
                saida += ", "
        saida += "]"                          
        return saida
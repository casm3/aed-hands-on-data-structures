from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    inicio = 0
    fim = len(array) - 1
    
    while inicio <= fim:
        meio = (inicio + fim) // 2

        if array[meio] == target:
            return meio
        elif array[meio] < target:
            inicio = meio + 1
        elif array[meio] > target:
            fim = meio - 1
        
    return -1
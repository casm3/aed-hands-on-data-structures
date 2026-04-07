from src.my_array import MyArray


def linear_search(array: MyArray, target: int) -> int:
    indice = 0

    while indice < len(array):
        if array[indice] == target:
            return indice
        indice += 1
        
    return -1
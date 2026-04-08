from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado.
    """
    begin: int = 0
    end: int = len(array) - 1
    while top <= end:
        mid: int = (end + top) // 2
        guess: int = array[mid]
        if guess == target:
            return mid
        if guess > target:
            begin = mid + 1
        else:
            end = mid - 1
    return -1

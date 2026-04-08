from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado.
    """
    begin: int = 0
    end: int = len(array) - 1
    while begin <= end:
        mid: int = (begin + end) // 2
        guess: int = array[mid]
        if guess == target:
            return mid
        if target > guess:
            begin = mid + 1
        else:
            end = mid - 1
    return -1

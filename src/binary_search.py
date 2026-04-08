from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado.
    """
    b = 0
    a = len(array)-1
    while b <= a:
        m = (b + a) // 2
        if array[m] == target:
            return m
        elif array[m] < target:
            b = m + 1
        else:
            a = m - 1
    return -1

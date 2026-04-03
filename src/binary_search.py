from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado.
    """
    baixo = 0
    alto = len(array) - 1

    while baixo <= alto:
        meio = (baixo + alto) // 2
        chute = array[meio]

        if chute == target:
            return meio
        if chute > target:
            alto = meio - 1
        else:
            baixo = meio + 1
    return -1

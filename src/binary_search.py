from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado.
    """
    inicio = 0 
    fim = len(array) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        valor = array.get(meio)

        if valor == target:
            return meio
        elif target < valor:
            fim = meio - 1
        else:
            inicio = meio + 1

    return -1
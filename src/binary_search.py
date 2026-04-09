from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado
    .
    """
    inicio = 0
    final = len(array) - 1

    while inicio <= final:
        meio = (inicio + final) // 2    

        if array[meio] == target:
            return meio
        
        elif array[meio] < target:
            inicio = meio + 1

        else:
            final = meio - 1
            
    return -1

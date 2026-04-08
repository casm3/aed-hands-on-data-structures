from src.my_array import MyArray


def binary_search(array: MyArray, target: int) -> int:
    """
    Realiza busca binária em um array ordenado.

    Deve retornar o índice do elemento ou -1 caso não encontrado.
    """
    array_pos = len(array) - 1
    l,r = 0, array_pos  
    mid_array = r // 2
    
    while l <= r :
        
        if array[mid_array] == target:
            
            return  mid_array
        
        elif array[mid_array]> target:
           
            r = mid_array - 1
            mid_array = (l + r) // 2

       
        elif array[mid_array] < target:
            
            l = mid_array + 1
            mid_array = (l + r) //2

    return -1
    
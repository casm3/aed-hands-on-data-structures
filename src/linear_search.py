from src.my_array import MyArray


def linear_search(array: MyArray, target: int) -> int:
    try:
        return array.data.index(target)
    except ValueError:
        return -1

from utils.util import rand_int as rand


def generate_random_array(size, min_val, max_val):
    return [rand(min_val, max_val) for _ in range(size)]
    # rand

def print_array(arr):
    print("Array:", arr)
    
def insert_element(arr, index, value):
    """_summary_

    Args:
        arr (_type_): _description_
        index (_type_): _description_
        value (_type_): 
        
        _description__type_: _description_
    _summary_
    arr.insert(index, value)    Inserts an element at a specified index in the array.
    """
    
    i = 0
    while i < len(arr):
        if i == index:
            arr.append(0)  # Increase size of array
            j = len(arr) - 1
            while j > i:
                arr[j] = arr[j - 1]
                j -= 1
            arr[i] = value
            return
        i += 1
        
def del_element(arr, index):
    """_summary_

    Args:
        arr (_type_): _description_
        index (_type_): _description_
        
    _summary_
    arr.pop(index)    Deletes an element at a specified index in the array.
    """
    
    i = 0
    while i < len(arr):
        if i == index:
            j = i
            while j < len(arr) - 1:
                arr[j] = arr[j + 1]
                j += 1
            arr.pop()  # Decrease size of array
            return
        i += 1 
        
def linear_search(arr, value) -> int:
    """_summary_

    Args:
        arr (_type_): _description_
        value (_type_): _description_

    Returns:
        bool: _description_
        
    _summary_
    Performs a linear search for a value in the array.
    """
    
    index = 0
    while index < len(arr):
        if arr[index] == value:
            return index        
        index += 1
    return -1

def binary_search(arr, value) -> int:
    """_summary_

    Args:
        arr (_type_): _description_
        value (_type_): _description_

    Returns:
        bool: _description_
        
    _summary_
    Performs a binary search for a value in a sorted array.
    """
    
    left = 0
    right = len(arr) - 1
    mid = (left + right) // 2
    while left <= right:
        if arr[mid] == value:
            return mid
        if arr[mid] < value:
            left = mid + 1
        elif arr[mid] > value:
            right = mid - 1
        mid = (left + right) // 2
    return -1

def binary_search_recursive(arr, value, left, right) -> int:
    """_summary_

    Args:
        arr (_type_): _description_
        value (_type_): _description_
        left (_type_): _description_
        right (_type_): _description_

    Returns:
        bool: _description_
        
    _summary_
    Performs a binary search for a value in a sorted array using recursion.
    """
    
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == value:
        return mid
    elif arr[mid] < value:
        return binary_search_recursive(arr, value, mid + 1, right)
    else:
        return binary_search_recursive(arr, value, left, mid - 1)
    
if __name__ == "__main__":
    arr = generate_random_array(10, 1, 100)
    print('---'*10)
    print_array(arr)
    insert_element(arr, 5, 999)
    print('---'*10)
    print_array(arr)
    del_element(arr, 3)
    print('---'*10)
    print_array(arr)
    x = linear_search(arr, arr[7])
    print('---'*10)
    print(f'Element found at index: {x}' if x != -1 else 'Element not found')
    x_ = linear_search(arr, 1000)
    print('---'*10)
    print(f'Element found at index: {x_}' if x_ != -1 else 'Element not found')
    arr.sort()
    print('---'*10)
    x_b = binary_search_recursive(arr, arr[4], 0, len(arr) - 1)
    print(f'Element found at index: {x_b}' if x_b != -1 else 'Element not found')
    x_b_ = binary_search_recursive(arr, 1000, 0, len(arr) - 1)
    print('---'*10)
    print(f'Element found at index: {x_b_}' if x_b_ != -1 else 'Element not found')
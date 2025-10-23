"""
Binary Search Implementation

Binary search is an efficient algorithm for finding an item from a sorted list.
It works by repeatedly dividing the search interval in half.

Time Complexity: O(log n)
Space Complexity: O(1) for iterative, O(log n) for recursive
"""

def binary_search_iterative(arr, target):
    """
    Iterative implementation of binary search.

    Args:
        arr: A sorted list of comparable elements
        target: The element to search for

    Returns:
        The index of target if found, otherwise -1
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        # Find the middle index (avoiding potential overflow)
        mid = left + (right - left) // 2

        # Check if target is at mid
        if arr[mid] == target:
            return mid

        # If target is greater, ignore left half
        elif arr[mid] < target:
            left = mid + 1

        # If target is smaller, ignore right half
        else:
            right = mid - 1

    # Target not found
    return -1


def binary_search_recursive(arr, target, left=0, right=None):
    """
    Recursive implementation of binary search.

    Args:
        arr: A sorted list of comparable elements
        target: The element to search for
        left: Left boundary of search (default 0)
        right: Right boundary of search (default len(arr) - 1)

    Returns:
        The index of target if found, otherwise -1
    """
    if right is None:
        right = len(arr) - 1

    # Base case: element not found
    if left > right:
        return -1

    # Find middle index
    mid = left + (right - left) // 2

    # Check if target is at mid
    if arr[mid] == target:
        return mid

    # If target is smaller, search left half
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)

    # If target is greater, search right half
    else:
        return binary_search_recursive(arr, target, mid + 1, right)


def demo():
    """Demonstrate binary search with various examples."""

    # Example 1: Basic search in sorted array
    print("Example 1: Basic Binary Search")
    numbers = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = 7

    result = binary_search_iterative(numbers, target)
    print(f"Array: {numbers}")
    print(f"Target: {target}")
    print(f"Iterative result: Index {result}")

    result_recursive = binary_search_recursive(numbers, target)
    print(f"Recursive result: Index {result_recursive}")
    print()

    # Example 2: Target not in array
    print("Example 2: Target Not Found")
    target = 8
    result = binary_search_iterative(numbers, target)
    print(f"Array: {numbers}")
    print(f"Target: {target}")
    print(f"Result: {result} (not found)")
    print()

    # Example 3: Searching for first element
    print("Example 3: First Element")
    target = 1
    result = binary_search_iterative(numbers, target)
    print(f"Array: {numbers}")
    print(f"Target: {target}")
    print(f"Result: Index {result}")
    print()

    # Example 4: Searching for last element
    print("Example 4: Last Element")
    target = 19
    result = binary_search_iterative(numbers, target)
    print(f"Array: {numbers}")
    print(f"Target: {target}")
    print(f"Result: Index {result}")
    print()

    # Example 5: Large array
    print("Example 5: Large Array")
    large_array = list(range(0, 1000, 2))  # Even numbers from 0 to 998
    target = 500
    result = binary_search_iterative(large_array, target)
    print(f"Array size: {len(large_array)}")
    print(f"Target: {target}")
    print(f"Result: Index {result}")
    print(f"Verification: large_array[{result}] = {large_array[result]}")


if __name__ == "__main__":
    demo()

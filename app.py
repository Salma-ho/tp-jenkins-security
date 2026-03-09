def add(a, b):
    """
    Simple addition function for testing purposes.
    
    Args:
        a (int): First number
        b (int): Second number
    
    Returns:
        int: Sum of a and b
    """
    return a + b

def multiply(a, b):
    """
    Simple multiplication function for testing purposes.
    
    Args:
        a (int): First number
        b (int): Second number
    
    Returns:
        int: Product of a and b
    """
    return a * b

if __name__ == "__main__":
    print("Simple math operations application")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"4 * 5 = {multiply(4, 5)}")

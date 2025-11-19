def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

def power(base, exponent):
    """Return the result of raising base to the power of exponent."""
    return base ** exponent

if __name__ == "__main__":
    # 测试函数
    print(f"5 + 3 = {add(5, 3)}")
    print(f"5 * 3 = {multiply(5, 3)}")
    print(f"5 ^ 3 = {power(5, 3)}")
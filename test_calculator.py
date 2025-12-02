"""Basic calculator tests"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    print("✓ Addition tests passed")

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5
    print("✓ Subtraction tests passed")

if __name__ == "__main__":
    test_add()
    test_subtract()
    print("\nAll tests passed!")

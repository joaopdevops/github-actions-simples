from addition import addition

def test_addition():
    assert addition(2, 3) == 5

def test_addition_negative():
    assert addition(-1, 1) == 0

def test_addition_zero():
    assert addition(0, 0) == 0

import pytest 
import math 

test_sqrt = 5
def test_sqrt():
    assert math.sqrt(5) == pytest.approx(2.24, rel=0.01)
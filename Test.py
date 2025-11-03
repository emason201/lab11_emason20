'''
Test
Ethan Mason
11/3/25
This section of code will test what has been set up to ensure any mistakes are caught
'''
import pytest
from Rotate import adjust_rotation

@pytest.mark.parametrize("input_val, expected", [
    (100, 100),
    (460, 100),
    (820, 100),
    (-100, 260),
    (-460, 260),
    (-820, 260),
])
def test_rotation_valid_inputs(input_val, expected):
    assert adjust_rotation(input_val) == expected

def test_rotation_non_numeric_input():
    with pytest.raises(TypeError):
        adjust_rotation("ninety")

def test_rotation_float_input():
    with pytest.raises(TypeError):
        adjust_rotation(45.5)
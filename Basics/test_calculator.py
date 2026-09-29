import pytest
import importlib.util

spec = importlib.util.spec_from_file_location("calculator", "02-Calculator.py")
calculator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calculator)

square = calculator.square

def test_negative():
  assert square(-2) == 4
  assert square(-3)== 9

def test_positive():
  assert square(2) == 4
  assert square(3) == 9 

def test_zero():
  assert square(0) == 0

def test_str():
  with pytest.raises(TypeError):
    square("cat")
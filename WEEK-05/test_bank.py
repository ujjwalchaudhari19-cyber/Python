import pytest
from bank import check_first_alpha

def test_is_hello():
  assert check_first_alpha("hello") == "$0"

def test_start_with_h():
  assert check_first_alpha("heyy") == "$20"

def test_otherwise():
  assert check_first_alpha("ujjwal") == "$100"
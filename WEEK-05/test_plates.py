import pytest
from vanityPlates import is_valid

def test_number_at_last():
  assert is_valid("AAA222") == True

def test_number_in_mid():
  assert is_valid("AAA22A") == False

def test_number_first():
  assert is_valid("1AAA") == None

def test_have_punctuation():
  assert is_valid("AA.12") == None

def test_len_exactly_two():
  assert is_valid("HI") == True
import pytest
from age_pytest import categorize_by_age
def test_categorize_by_age():
    assert categorize_by_age(7) == "Child"
    
# python -m pytest .\age_pytest.py -v
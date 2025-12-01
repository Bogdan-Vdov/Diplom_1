import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from praktikum.bun import Bun
from tests.data import BUN_DATA


class TestBun:
    def setup_method(self):
        self.bun = Bun(BUN_DATA[3][0], BUN_DATA[3][1])
    
    def test_get_name(self):
        """Тестируем получение названия булочки"""
        assert self.bun.get_name() == "Булочка"
    
    def test_get_price(self):
        """Тестируем получение цены булочки"""
        assert self.bun.get_price() == 100.0
    
    @pytest.mark.parametrize("name,price", BUN_DATA[:3])
    def test_bun_initialization(self, name, price):
        """Тестируем инициализацию булочки с разными параметрами"""
        bun = Bun(name, price)
        assert bun.get_name() == name
        assert bun.get_price() == price
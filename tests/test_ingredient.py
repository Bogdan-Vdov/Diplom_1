import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from praktikum.ingredient import Ingredient
from tests.data import INGREDIENT_DATA


class TestIngredient:
    def setup_method(self):
        self.ingredient = Ingredient(INGREDIENT_DATA[0][0], INGREDIENT_DATA[0][1], INGREDIENT_DATA[0][2])
    
    def test_get_price(self):
        """Тестируем получение цены ингредиента"""
        assert self.ingredient.get_price() == 50.0
    
    def test_get_name(self):
        """Тестируем получение названия ингредиента"""
        assert self.ingredient.get_name() == "Сыр"
    
    def test_get_type(self):
        """Тестируем получение типа ингредиента"""
        assert self.ingredient.get_type() == "FILLING"
    
    @pytest.mark.parametrize("ingredient_type,name,price", INGREDIENT_DATA)
    def test_ingredient_initialization(self, ingredient_type, name, price):
        """Тестируем инициализацию ингредиента с разными параметрами"""
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type
        assert ingredient.get_name() == name
        assert ingredient.get_price() == price
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestIngredient:
    def test_get_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'сметана', 50)
        return ingredient.get_price() == 50

    def test_get_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, 'лук', 5)
        return ingredient.get_name() == 'лук'

    def test_get_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, 'селёдка', 150)
        return ingredient.get_type() == INGREDIENT_TYPE_FILLING

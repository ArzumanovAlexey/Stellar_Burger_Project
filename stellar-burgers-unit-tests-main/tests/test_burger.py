from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE


class TestBurger:
    def test_set_buns_success(self):
        mock_bun = Mock(spec=Bun)
        burger = Burger()
        burger.set_buns(mock_bun)

        assert burger.bun == mock_bun

    def test_add_ingredient_success(self):
        mock_ing = Mock(spec=Ingredient)
        burger = Burger()
        burger.add_ingredient(mock_ing)

        assert burger.ingredients != []

    def test_remove_ingredient_success(self):
        burger = Burger()
        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.remove_ingredient(1)

        assert len(burger.ingredients) == 1

    def test_remove_ingredient_incorrect_index_error(self):
        burger = Burger()
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)

    def test_move_ingredient_success(self):
        burger = Burger()
        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.move_ingredient(0, 1)

        assert burger.ingredients[0] == mock_ingredient_2

    def test_get_price_calculate_correct(self):
        burger = Burger()

        mock_bun = Mock(spec=Bun)
        mock_bun.get_price.return_value = 5
        burger.bun = mock_bun

        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)
        mock_ingredient_1.get_price.return_value = 2
        mock_ingredient_2.get_price.return_value = 3
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]

        assert burger.get_price() == 5 * 2 + 2 + 3

    def test_get_receipt_correct(self):
        burger = Burger()

        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = 'кунжутная'
        mock_bun.get_price.return_value = 5
        burger.bun = mock_bun

        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_1.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient_1.get_name.return_value = 'майонез'
        mock_ingredient_1.get_price.return_value = 3
        burger.ingredients = [mock_ingredient_1]
        receipt = burger.get_receipt()

        assert receipt == '(==== кунжутная ====)\n= sauce майонез =\n(==== кунжутная ====)\n\nPrice: 13'

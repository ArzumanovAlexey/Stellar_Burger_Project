from praktikum.bun import Bun


class TestBun:
    def test_get_name_bun(self):
        bun = Bun('Золотая', 150.20)
        assert bun.get_name() == 'Золотая'

    def test_get_price_bun(self):
        bun = Bun('Золотая', 150.20)
        assert bun.get_price() == 150.20
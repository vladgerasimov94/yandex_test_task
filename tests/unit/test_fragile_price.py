import pytest
from assertpy import assert_that

from app.delivery_task import get_fragile_price


@pytest.mark.all_tests
@pytest.mark.unit
@pytest.mark.fragile
class TestFragilePrice:
    test_params = (
        pytest.param(False, 5, 0, id="no_fragile_small_dist"),
        pytest.param(True, 5, 300, id="fragile_small_dist"),
        pytest.param(True, 30, 300, id="fragile_big_dist"),
    )

    @pytest.mark.parametrize("is_fragile, distance, expected", test_params)
    def test_get_fragile_price(self, is_fragile, distance, expected):
        actual_fragile_price = get_fragile_price(is_fragile, distance)
        assert_that(
            actual_fragile_price,
            description=f"Актуальная цена '{actual_fragile_price}' не соответствует ожидаемой '{expected}'",
        ).is_equal_to(expected)

    def test_get_fragile_price_invalid_distance(self):
        with pytest.raises(ValueError, match="Хрупкие грузы нельзя возить на расстояние более 30 км"):
            get_fragile_price(is_fragile=True, distance=31)

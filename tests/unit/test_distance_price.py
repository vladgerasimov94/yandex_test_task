import pytest
from assertpy import assert_that

from app.delivery_task import get_distance_price


@pytest.mark.all_tests
@pytest.mark.distance
@pytest.mark.unit
class TestDeliveryPrice:
    test_params = (
        pytest.param(1, 50),
        pytest.param(2, 50),
        pytest.param(3, 100),
        pytest.param(10, 100),
        pytest.param(11, 200),
        pytest.param(30, 200),
        pytest.param(31, 300),
        pytest.param(100, 300),
    )

    @pytest.mark.parametrize("distance, expected", test_params)
    def test_get_distance_price(self, distance, expected):
        actual_distance_price = get_distance_price(distance)
        assert_that(
            actual_distance_price,
            description=f"Актуальная цена за переданное расстояние '{distance}' не равна ожидаемой '{expected}'",
        ).is_equal_to(expected)

    @pytest.mark.parametrize("distance", [0, -1, -100])
    def test_get_distance_price_invalid_distance(self, distance):
        with pytest.raises(ValueError, match=f"Невалидное расстояние: {distance}"):
            get_distance_price(distance)

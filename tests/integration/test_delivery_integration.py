import allure
import pytest
from assertpy.assertpy import assert_that

from app.delivery_task import (
    delivery_price,
    Dimensions,
    WorkloadDeliveryService,
)


@allure.feature("Integration")
@pytest.mark.integration
@pytest.mark.all_tests
class TestDeliveryIntegration:
    # POSITIVE CASES

    pairwise_valid_params = (
        pytest.param(0.1, Dimensions.BIG, True, WorkloadDeliveryService.VERY_HIGH, 880.0),
        pytest.param(1, Dimensions.SMALL, False, WorkloadDeliveryService.HIGH, 400.0),
        pytest.param(1.5, Dimensions.BIG, True, WorkloadDeliveryService.INCREASED, 660.0),
        pytest.param(2, Dimensions.SMALL, False, WorkloadDeliveryService.DEFAULT, 400.0),
        pytest.param(3, Dimensions.SMALL, False, WorkloadDeliveryService.INCREASED, 400.0),
        pytest.param(5, Dimensions.BIG, True, WorkloadDeliveryService.DEFAULT, 600.0),
        pytest.param(9, Dimensions.SMALL, False, WorkloadDeliveryService.VERY_HIGH, 400.0),
        pytest.param(10, Dimensions.BIG, True, WorkloadDeliveryService.HIGH, 840.0),
        pytest.param(11, Dimensions.BIG, True, WorkloadDeliveryService.VERY_HIGH, 1120.0),
        pytest.param(20, Dimensions.SMALL, False, WorkloadDeliveryService.HIGH, 420.0),
        pytest.param(29, Dimensions.BIG, True, WorkloadDeliveryService.INCREASED, 840.0),
        pytest.param(30, Dimensions.SMALL, False, WorkloadDeliveryService.DEFAULT, 400.0),
        pytest.param(31, Dimensions.SMALL, False, WorkloadDeliveryService.INCREASED, 480.0),
        pytest.param(100, Dimensions.SMALL, False, WorkloadDeliveryService.VERY_HIGH, 640.0),
    )

    @pytest.mark.parametrize("distance, dimension, is_fragile, workload, expected", pairwise_valid_params)
    @allure.title("Расчет стоимости доставки. Валидные кейсы")
    def test_delivery_price_valid(self, distance, dimension, is_fragile, workload, expected):
        actual_price = delivery_price(distance, dimension, is_fragile, workload)
        assert_that(
            actual_price, description=f"Ожидаемая цена {expected} не совпала с актуальной: {actual_price}"
        ).is_equal_to(expected)

    # NEGATIVE CASES

    @allure.title("Проверка ошибки расчета стоимости при невалидном расстоянии")
    def test_delivery_price_invalid_distance(self):
        with pytest.raises(ValueError, match=f"Расстояние должно быть больше 0. Получено: {(val:=-5)}"):
            delivery_price(val, Dimensions.SMALL, False, WorkloadDeliveryService.DEFAULT)

    @allure.title("Проверка ошибки расчета стоимости при невалидных габаритах")
    def test_delivery_price_invalid_dimension(self):
        with pytest.raises(TypeError, match="Некорректный тип dimension"):
            delivery_price(10, "SMALL", False, WorkloadDeliveryService.DEFAULT)

    @allure.title("Проверка ошибки расчета стоимости при некорректной загруженности")
    def test_delivery_price_invalid_workload(self):
        with pytest.raises(TypeError, match="Некорректный тип delivery_workload"):
            delivery_price(10, Dimensions.SMALL, False, "HIGH")

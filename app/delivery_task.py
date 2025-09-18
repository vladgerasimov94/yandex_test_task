from enum import Enum


class Dimensions(Enum):
    BIG = 200
    SMALL = 100


class WorkloadDeliveryService(Enum):
    VERY_HIGH = 1.6
    HIGH = 1.4
    INCREASED = 1.2
    DEFAULT = 1


def get_distance_price(distance: int | float) -> int:
    """Additional price due to distance of destination"""
    if distance > 30:
        return 300
    elif 10 < distance <= 30:
        return 200
    elif 2 < distance <= 10:
        return 100
    elif 0 < distance <= 2:
        return 50
    else:
        raise ValueError(f"Невалидное расстояние: {distance}")


def get_fragile_price(is_fragile: bool, distance: int | float):
    """Additional price due to fragility"""
    if not is_fragile:
        return 0
    if distance > 30:
        raise ValueError("Хрупкие грузы нельзя возить на расстояние более 30 км")
    return 300


def _check_params_correct(distance: int | float, dimension: Dimensions, delivery_workload: WorkloadDeliveryService):
    """helper function to check if parameters are valid"""
    if not isinstance(dimension, Dimensions):
        raise TypeError("Некорректный тип dimension")

    if not isinstance(delivery_workload, WorkloadDeliveryService):
        raise TypeError("Некорректный тип delivery_workload")

    if distance <= 0:
        raise ValueError(f"Расстояние должно быть больше 0. Получено: {distance}")


def delivery_price(
    distance: int | float, dimension: Dimensions, is_fragile: bool, delivery_workload: WorkloadDeliveryService
) -> float:
    """Main func to calculate delivery price"""
    minimal_price = 400.0

    _check_params_correct(distance, dimension, delivery_workload)

    distance_price = get_distance_price(distance=distance)
    fragile_price = get_fragile_price(is_fragile=is_fragile, distance=distance)

    total_price = (distance_price + dimension.value + fragile_price) * delivery_workload.value

    if total_price < minimal_price:
        return minimal_price

    return total_price


if __name__ == "__main__":
    print(
        delivery_price(
            distance=30, dimension=Dimensions.SMALL, is_fragile=True, delivery_workload=WorkloadDeliveryService.HIGH
        )
    )

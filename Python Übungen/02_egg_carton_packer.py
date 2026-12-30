def count_full_cartons(eggs: int, capacity: int) -> int:
    return eggs // capacity


def count_loose_eggs(eggs: int, capacity: int) -> int:
    return eggs % capacity


def calculate_minimum_cartoons(eggs: int, capacity: int) -> int:
    return count_full_cartons(eggs, capacity) + 1

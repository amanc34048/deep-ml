def distance(a: list[int | float], b: list[int | float]) -> float:
    if len(a) != len(b):
        raise ValueError("Points must have the same number of dimensions.")
    result = sum((a[i] - b[i]) ** 2 for i in range(len(a))) ** 0.5
    return result

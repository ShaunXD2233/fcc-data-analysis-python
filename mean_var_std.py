import numpy as np


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers, dtype=float).reshape(3, 3)

    metrics = {
        "mean": np.mean,
        "variance": np.var,
        "standard deviation": np.std,
        "max": np.max,
        "min": np.min,
        "sum": np.sum,
    }

    calculations = {}
    for key, func in metrics.items():
        axis0 = func(matrix, axis=0).tolist()
        axis1 = func(matrix, axis=1).tolist()
        flattened = func(matrix).item()
        calculations[key] = [axis0, axis1, flattened]

    return calculations

if __name__ == "__main__":
    print(calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))

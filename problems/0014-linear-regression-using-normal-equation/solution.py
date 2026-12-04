import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X_arr = np.array(X, dtype=float)
    y_arr = np.array(y, dtype=float)

    theta = np.linalg.pinv(X_arr.T @ X_arr) @ X_arr.T @ y_arr


    return np.round(theta, 4).tolist()
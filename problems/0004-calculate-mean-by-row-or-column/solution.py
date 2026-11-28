def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if not matrix or not matrix[0]:
        return []

    if mode == "row":
        return [sum(row) / len(row) for row in matrix]

    elif mode == "column":
        num_rows = len(matrix)
        num_cols = len(matrix[0])
        return [
            sum(matrix[row][col] for row in range(num_rows)) / num_rows
            for col in range(num_cols)
        ]

    else:
        raise ValueError("Invalid mode. Choose 'row' or 'column'.")
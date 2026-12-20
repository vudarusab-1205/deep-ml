import math

def calculate_eigenvalues(matrix: list[list[float | int]]) -> list[float]:
    a, b = matrix[0][0], matrix[0][1]
    c, d = matrix[1][0], matrix[1][1]
    
    
    trace = a + d
    determinant = (a * d) - (b * c)
    
    
    discriminant = (trace ** 2) - (4 * determinant)
    
    if discriminant < 0:
        raise ValueError("Matrix has complex eigenvalues.")
        
    sqrt_disc = math.sqrt(discriminant)
    
    
    lambda_1 = (trace + sqrt_disc) / 2
    lambda_2 = (trace - sqrt_disc) / 2
    
    
    return sorted([lambda_1, lambda_2], reverse=True)

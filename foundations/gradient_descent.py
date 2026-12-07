import sympy as sp
class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = float(init)
        for _ in range(iterations):
            grad = 2 * x
            x=x-learning_rate * grad
        if x==5.0:
            return int(x)
        else:
            return round(x,5)

            
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        pass

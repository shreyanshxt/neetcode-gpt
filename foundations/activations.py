import numpy as np
from numpy.typing import NDArray


class Solution:
    
    def sigmoid(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array
        z_clipped = np.clip(z, -500, 500)
        answer = 1 / (1 + np.exp(-z_clipped))

        return np.round(answer, 5)
        pass

    def relu(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array
        answer_1=np.maximum(0, z) 
        return np.round(answer_1,5)
        pass

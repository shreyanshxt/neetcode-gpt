import numpy as np
from numpy.typing import NDArray
from typing import Tuple


class Solution:
    def backward(self, x: NDArray[np.float64], w: NDArray[np.float64], b: float, y_true: float) -> Tuple[NDArray[np.float64], float]:
        # x: 1D input array
        # w: 1D weight array
        # b: scalar bias
        # y_true: true target value
        #
        z= np.dot(x,w) +b 
        y_hat = 1.0/(1.0+np.exp(-z))
        error = y_hat - y_true
        sigmoid_der =y_hat * (1.0-y_hat)
        delta = error * sigmoid_der
        dl_dw= delta * x
        dl_db = delta
        # Forward: z = dot(x, w) + b, y_hat = sigmoid(z)
        # Loss: L = 0.5 * (y_hat - y_true)^2
        return np.round(dl_dw,5), np.round(dl_db,5)
        

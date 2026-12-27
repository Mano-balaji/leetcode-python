import numpy as np
from typing import List
class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        arr = np.array(matrix)
        arr1 = np.transpose(arr)
        return arr1.tolist()
        
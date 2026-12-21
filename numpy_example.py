import sys
import numpy as np

x = 12
y = np.int8(12)

print(sys.getsizeof(x))
print(y.itemsize)
import sys
x = 12
print(sys.getsizeof(x))
# Prints 28.

import numpy as np
y = np.int8(12)
print(y.itemsize)
# Prints 1.

l = list(range(100000))
a = np.arange(100000)

# Code run on the Jupyter Notebook:
"""
%time sum([x * 2 for x in l]) # python
%time np.sum(a * 2) # numpy
"""
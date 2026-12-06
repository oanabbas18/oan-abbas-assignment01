import sys

import matplotlib
import numpy as np
import pandas as pd

print(f"Environment folder: {sys.prefix}")
print(f"NumPy version:      {np.__version__}")
print(f"Pandas version:     {pd.__version__}")
print(f"Matplotlib version: {matplotlib.__version__}")

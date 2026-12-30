import sys
import numpy as np
import pandas as pd
import sklearn
import torch

print("===== MY AI DEVELOPMENT ENVIRONMENT =====")

print("Python:", sys.version)
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Scikit-learn:", sklearn.__version__)
print("PyTorch:", torch.__version__)

print("Apple GPU Available:", torch.backends.mps.is_available())

print("===== SETUP SUCCESSFUL =====")
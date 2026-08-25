import numpy
import pandas
import sklearn
import torch

print("numpy:", numpy.__version__)
print("pandas:", pandas.__version__)
print("sklearn:", sklearn.__version__)
print("torch:", torch.__version__)
print("GPU可用:", torch.cuda.is_available())
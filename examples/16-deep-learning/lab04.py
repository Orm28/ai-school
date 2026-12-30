import torch
from torch import nn
m=nn.Linear(2,3)
print(m(torch.ones(4,2)).shape)

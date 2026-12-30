import torch
a=torch.tensor([2.,4.]);p=torch.tensor([1.,5.])
print(torch.nn.functional.mse_loss(p,a).item())

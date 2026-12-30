import torch
x=torch.tensor(3.,requires_grad=True)
(x*x).backward()
print(x.grad.item())

import torch
from torch import nn
m=nn.Linear(2,1)
torch.save(m.state_dict(),"weights.pt")
fresh=nn.Linear(2,1)
fresh.load_state_dict(torch.load("weights.pt",weights_only=True))
with torch.no_grad(): print(fresh(torch.ones(1,2)).shape)

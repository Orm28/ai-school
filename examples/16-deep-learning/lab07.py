import torch
from torch import nn
torch.manual_seed(7)
x=torch.tensor([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
y=torch.tensor([0,1,1,0])
model=nn.Sequential(nn.Linear(2,8),nn.ReLU(),nn.Linear(8,2))
opt=torch.optim.Adam(model.parameters(),lr=.05)
loss_fn=nn.CrossEntropyLoss()
for _ in range(120):
    opt.zero_grad()
    loss=loss_fn(model(x),y)
    loss.backward()
    opt.step()
model.eval()
with torch.no_grad():
    print(model(x).argmax(dim=1).tolist())

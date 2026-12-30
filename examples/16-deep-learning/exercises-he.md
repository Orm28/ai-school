# Deep Learning, Transformers ו-Fine-tuning — 10 תרגילים

## PRO16-1 — Tensor

צרו טנזור וראו shape.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: torch.Size([2, 2])

רמז: 

פתרון:

```
import torch
x=torch.tensor([[1.,2.],[3.,4.]])
print(x.shape)
```

## PRO16-2 — מכפלה

בצעו dot product.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: 11

רמז: 

פתרון:

```
import torch
a=torch.tensor([1.,2.]);b=torch.tensor([3.,4.]);print(torch.dot(a,b).item())
```

## PRO16-3 — ReLU

החליפו שליליים באפס.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: [0,0,3]

רמז: 

פתרון:

```
import torch
print(torch.relu(torch.tensor([-2.,0.,3.])))
```

## PRO16-4 — Linear layer

מדדו צורת פלט.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: [4,3]

רמז: 

פתרון:

```
import torch
from torch import nn
m=nn.Linear(2,3)
print(m(torch.ones(4,2)).shape)
```

## PRO16-5 — Loss

מדדו MSE ידני ובספרייה.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: 1.0

רמז: 

פתרון:

```
import torch
a=torch.tensor([2.,4.]);p=torch.tensor([1.,5.])
print(torch.nn.functional.mse_loss(p,a).item())
```

## PRO16-6 — גרדיאנט

חשבו נגזרת של x².

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: 6

רמז: 

פתרון:

```
import torch
x=torch.tensor(3.,requires_grad=True)
(x*x).backward()
print(x.grad.item())
```

## PRO16-7 — אימון XOR

אמנו רשת זעירה.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: בדרך כלל [0,1,1,0]; אלו דוגמאות האימון.

רמז: 

פתרון:

```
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

```

## PRO16-8 — Inference

טענו משקל ושמרו state_dict מקומי.

פתחו את הטרמינל בתיקיית הפרק. התקינו torch. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: [1,1]; אל תטענו קבצים לא מהימנים.

רמז: 

פתרון:

```
import torch
from torch import nn
m=nn.Linear(2,1)
torch.save(m.state_dict(),"weights.pt")
fresh=nn.Linear(2,1)
fresh.load_state_dict(torch.load("weights.pt",weights_only=True))
with torch.no_grad(): print(fresh(torch.ones(1,2)).shape)
```

## PRO16-9 — Tokenizer · אופציונלי

טענו tokenizer של מודל ציבורי.

פתחו את הטרמינל בתיקיית הפרק. python -m pip install transformers פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: רשימת טוקנים; דורש אינטרנט בהורדה הראשונה.

רמז: 

פתרון:

```
from transformers import AutoTokenizer
t=AutoTokenizer.from_pretrained("distilbert/distilbert-base-uncased")
print(t.tokenize("Hello AI school"))
```

## PRO16-10 — בחירת RAG/LoRA

בחרו גישה למדריך שמשתנה מדי שבוע לעומת סגנון תשובה.

כתבו הצעה ומדד הערכה.

תוצאה: RAG לידע משתנה; fine-tuning/LoRA עשוי להתאים לסגנון לאחר בדיקה.

רמז: 

פתרון:

```
Knowledge freshness → RAG
Behavior adaptation → evaluate prompt, then LoRA if justified
```

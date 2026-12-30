# Machine Learning, מתמטיקה שימושית והערכה — 10 תרגילים

## PRO15-1 — ממוצע

חשבו baseline פשוט.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: 5

רמז: 

פתרון:

```
nums=[2,4,6,8]
print(sum(nums)/len(nums))
```

## PRO15-2 — MAE

מדדו שגיאת תחזית.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: 1.0

רמז: 

פתרון:

```
actual=[2,4,6]; pred=[3,4,4]
print(sum(abs(a-b) for a,b in zip(actual,pred))/len(actual))
```

## PRO15-3 — וקטורים ומטריצה

בדקו צורת מערך.

פתחו את הטרמינל בתיקיית הפרק. התקינו numpy. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: (3, 2)

רמז: 

פתרון:

```
import numpy as np
X=np.array([[1,2],[3,4],[5,6]])
print(X.shape)
```

## PRO15-4 — Pandas נתונים חסרים

נקו שורה חסרה.

פתחו את הטרמינל בתיקיית הפרק. התקינו pandas. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: (2, 1)

רמז: 

פתרון:

```
import pandas as pd
df=pd.DataFrame({"x":[1,None,3]})
print(df.dropna().shape)
```

## PRO15-5 — פיצול

חלקו Iris ל-train/test.

פתחו את הטרמינל בתיקיית הפרק. התקינו scikit-learn. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: 120, 30

רמז: 

פתרון:

```
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
X,y=load_iris(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
print(len(Xtr),len(Xte))
```

## PRO15-6 — מודל סיווג

אמנו Pipeline והדפיסו דיוק.

פתחו את הטרמינל בתיקיית הפרק. התקינו scikit-learn. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: ציון בתחום 0–1, תלוי בגרסה

רמז: 

פתרון:

```
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
X,y=load_iris(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000))
m.fit(Xtr,ytr)
pred=m.predict(Xte)
print(accuracy_score(yte,pred))
```

## PRO15-7 — Confusion matrix

הציגו מטריצה.

פתחו את הטרמינל בתיקיית הפרק. התקינו scikit-learn. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: מטריצה 3×3

רמז: 

פתרון:

```
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
X,y=load_iris(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000))
m.fit(Xtr,ytr)
pred=m.predict(Xte)
from sklearn.metrics import confusion_matrix
print(confusion_matrix(yte,pred))
```

## PRO15-8 — Precision ו-Recall

השוו שני מדדים.

פתחו את הטרמינל בתיקיית הפרק. התקינו scikit-learn. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: 0.5, 0.5

רמז: 

פתרון:

```
from sklearn.metrics import precision_score,recall_score
y=[1,1,0,0];p=[1,0,1,0]
print(precision_score(y,p),recall_score(y,p))
```

## PRO15-9 — Cross-validation

העריכו על מספר פיצולים.

פתחו את הטרמינל בתיקיית הפרק. התקינו scikit-learn. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: ממוצע דיוק ב-validation

רמז: 

פתרון:

```
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
X,y=load_iris(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000))
m.fit(Xtr,ytr)
pred=m.predict(Xte)
from sklearn.model_selection import cross_val_score
print(cross_val_score(m,Xtr,ytr,cv=3).mean())
```

## PRO15-10 — Clustering

קבצו נקודות בלי תוויות.

פתחו את הטרמינל בתיקיית הפרק. התקינו scikit-learn. פתחו את lab10.py, נסו לפני עיון בפתרון, שמרו והריצו python lab10.py.

תוצאה: שתי קבוצות; מספרי התוויות שרירותיים.

רמז: 

פתרון:

```
from sklearn.cluster import KMeans
X=[[0,0],[0,1],[10,10],[10,11]]
m=KMeans(n_clusters=2,n_init=10,random_state=42).fit(X)
print(m.labels_)
```

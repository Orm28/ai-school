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

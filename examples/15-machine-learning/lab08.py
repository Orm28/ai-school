from sklearn.metrics import precision_score,recall_score
y=[1,1,0,0];p=[1,0,1,0]
print(precision_score(y,p),recall_score(y,p))

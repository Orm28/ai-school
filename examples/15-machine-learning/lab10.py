from sklearn.cluster import KMeans
X=[[0,0],[0,1],[10,10],[10,11]]
m=KMeans(n_clusters=2,n_init=10,random_state=42).fit(X)
print(m.labels_)

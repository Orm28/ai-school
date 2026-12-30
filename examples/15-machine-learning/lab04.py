import pandas as pd
df=pd.DataFrame({"x":[1,None,3]})
print(df.dropna().shape)

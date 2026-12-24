# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np
from pathlib import Path
folder=Path(__file__).resolve().parent
rows=[[i+1,f"2026-12-{i+1:02}",["North","South","East"][i%3],["Electronics","Books"][i%2],["Phone","Notebook"][i%2],i+2,100+(i%2)*50] for i in range(16)]
df=pd.DataFrame(rows,columns=["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"])
df.loc[2,"Units_Sold"]=np.nan; df.loc[4,"Region"]=None; df.loc[6,"Unit_Price"]=np.nan
df=pd.concat([df,df.iloc[[0,1]]],ignore_index=True)
df.to_csv(folder/"sales_raw.csv",index=False)
df=df.drop_duplicates().copy()
for col in ["Units_Sold","Unit_Price"]: df[col]=df[col].fillna(df[col].median())
for col in ["Region","Category","Product"]: df[col]=df[col].fillna(df[col].mode()[0])
df["Total_Sales"]=df["Units_Sold"].mul(df["Unit_Price"])
print(df.loc[df.Total_Sales>500]); print(df.iloc[:5])
for col in ["Region","Category"]:
    summary=df.groupby(col).Total_Sales.agg(["sum","mean","count"]); print(summary); summary.to_csv(folder/f"summary_{col.lower()}.csv")
print(df.describe()); df.to_csv(folder/"sales_cleaned.csv",index=False)

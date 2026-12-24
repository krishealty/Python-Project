# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 5
# Question Number: 5.2

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
folder=Path(__file__).resolve().parent
subjects=["Math","Physics","English","Python","Chemistry"]
rng=np.random.default_rng(42)
base=np.linspace(30,96,25)[:,None]
df=pd.DataFrame(np.clip(np.rint(base+rng.normal(0,8,(25,5))),0,100).astype(int),columns=subjects)
df.insert(0,"Student",[f"Student {i+1}" for i in range(25)])
df["Total"]=df[subjects].sum(axis=1); df["Percentage"]=df.Total/5
df["Grade"]=pd.cut(df.Percentage,[-1,39.999,59.999,74.999,89.999,100],labels=["F","D","C","B","A"])
df.to_csv(folder/"student_marks.csv",index=False)
print(df); print(df[subjects].mean())
fig,ax=plt.subplots(figsize=(8,5)); bars=ax.bar(subjects,df[subjects].mean(),color=["#2563eb","#059669","#d97706","#9333ea","#dc2626"],label="Average marks"); ax.bar_label(bars,fmt="%.1f"); ax.set(title="Average marks by subject",ylabel="Marks",ylim=(0,100)); ax.grid(axis="y",alpha=.25); ax.legend(); fig.tight_layout(); fig.savefig(folder/"subject_averages.png",dpi=300); plt.close(fig)
counts=df.Grade.value_counts(); counts=counts[counts>0]; fig,ax=plt.subplots(figsize=(7,5)); wedges,*_=ax.pie(counts,labels=counts.index,autopct="%1.1f%%",explode=[.1]+[0]*(len(counts)-1),startangle=90); ax.legend(wedges,counts.index,title="Grades"); ax.set_title("Grade distribution"); fig.tight_layout(); fig.savefig(folder/"grade_distribution.png",dpi=300); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5)); ax.hist(df.Percentage,bins=range(0,101,10),edgecolor="black",label="Students"); ax.set(title="Overall percentage distribution",xlabel="Percentage",ylabel="Frequency"); ax.grid(axis="y",alpha=.25); ax.legend(); fig.tight_layout(); fig.savefig(folder/"percentage_histogram.png",dpi=300); plt.close(fig)

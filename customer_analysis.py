#!/usr/bin/env python
# coding: utf-8

# In[1]:


pip install pandas matplotlib seaborn numpy


# In[4]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[6]:


df=pd.read_csv(r"C:\Users\HP Laptop\Downloads\customer_churn.csv")
df.head()


# In[7]:


df.info()
df.describe()
df.shape
df.columns


# In[8]:


df.isnull().sum()


# In[9]:


df['TotalCharges']=pd.to_numeric(df['TotalCharges'])


# In[10]:


df.groupby('Contract')['MonthlyCharges'].sum()


# In[11]:


df.groupby('Contract')['MonthlyCharges'].mean()


# In[12]:


df.groupby('PaymentMethod')['Churn'].sum()


# In[13]:


top_customers=df.sort_values(
    by='TotalCharges',
    ascending=False
).head(10)
top_customers


# In[14]:


churn_rate=df['Churn'].mean()*100
print(churn_rate)


# In[15]:


df.groupby('SeniorCitizen')['Churn'].mean()*100


# In[17]:


pivot1=pd.pivot_table(
    df,
    values='MonthlyCharges',
    index='Contract',
    columns='PaperlessBilling',
    aggfunc='mean'
)
pivot1


# In[18]:


pivot2=pd.pivot_table(
    df,
    values='Churn',
    index='PaymentMethod',
    columns='Contract',
    aggfunc='mean'
)
pivot2


# In[20]:


sns.countplot(x="Contract",data=df)
plt.show()


# In[21]:


sns.countplot(x='Churn',data=df)
plt.show()


# In[22]:


sns.boxplot(
    x='Contract',
    y='MonthlyCharges',
    data=df
)
plt.show()


# In[24]:


sns.barplot(
    x='PaymentMethod',
    y='Churn',
    data=df
)
plt.xticks(rotation=45)
plt.show()


# In[26]:


numeric_df=df.select_dtypes(include='number')
sns.heatmap(
    numeric_df.corr(),
    annot=True
)
plt.show()


# In[ ]:





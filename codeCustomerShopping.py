#!/usr/bin/env python
# coding: utf-8

# In[51]:


import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv')


# In[52]:


df.head()


# In[53]:


df.info()


# In[54]:


df.describe#(include='all')


# In[55]:


df.describe(include='all')


# In[56]:


df.isnull().sum()


# In[57]:


df['Review Rating'] = df.groupby('Category')['Review Rating'] \
                         .transform(lambda x: x.fillna(x.median()))


# In[58]:


df.isnull().sum()


# In[62]:


# snake casing for better usage
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})


# In[63]:


df.columns


# In[66]:


#create age_group column to catgory in 4 age groups
labels = ['Young Adult','Adult','Middle-Aged','Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels )


# In[67]:


df[['age','age_group']].head(10)


# In[72]:


df['previous_purchases'].head()



# In[76]:


frequency_mapping = {
    'Weekly': 7,
    'Bi-Weekly': 14,
    'Fortnightly': 14,
    'Monthly': 30,
    'Every 3 Months': 90,
    'Quarterly': 90,
    'Annually': 365
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)


# In[77]:


df[['purchase_frequency_days', 'frequency_of_purchases']].head(10)


# In[78]:


df[['discount_applied','promo_code_used']].head(10)


# In[81]:


(df['discount_applied'] == df['promo_code_used']).all()


# In[82]:


df.columns


# In[83]:


df = df.drop('promo_code_used', axis=1)


# In[84]:


df.columns


# In[90]:


get_ipython().system(' pip install psycopg2.binary sqlalchemy')


# In[101]:


from sqlalchemy import create_engine

username = "postgres"
password = "1234"
host = "localhost"
port = "5433"
database = "customer_shopping_behavior"

engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

table_name = "customer"  # name of the table you want in the database

df.to_sql(
    table_name,
    engine,
    if_exists="replace",  # replace table if it exists
    index=False           # do not write DataFrame index as a column
)

print("DataFrame successfully loaded into PostgreSQL!")

try:
    conn = engine.connect()
    print("Connected successfully!")
    conn.close()
except Exception as e:
    print("Connection failed:", e)



# In[ ]:


get_ipython().system('pip install pyodbc sqlalchemy')


# In[ ]:





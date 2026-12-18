#!/usr/bin/env python
# coding: utf-8

# In[1]:


#module import
import pandas as pd              


# In[11]:


#Data loading
dataset =pd.read_csv(r"D:\Uber trip dataset analysis(AK)\Excel data\uber-raw-data-sep14-clean.csv")


# In[12]:


# one row data showing
dataset.head(2)


# In[13]:


#data type show
dataset.dtypes


# In[14]:


#check null values
dataset.isnull().sum()


# In[15]:


#change data types
dataset['Date/Time']=dataset['Date/Time'].astype("datetime64[ns]")


# In[16]:


#information extract date/time
dataset['Day of name']=dataset['Date/Time'].dt.day_name()
dataset['Day']=dataset['Date/Time'].dt.day
dataset['Month']=dataset['Date/Time'].dt.month
dataset['Year']=dataset['Date/Time'].dt.year
dataset['Hour']=dataset['Date/Time'].dt.hour


# In[23]:


def am_pm_create(hour):
    if 0<=hour<=12 :
        return "AM"
    elif 12<hour<23:
        return"PM"


# In[25]:


dataset['AM/PM']=dataset['Hour'].apply(am_pm_create)


# In[26]:


dataset.head(4)


# In[21]:


dataset['Hour'].unique()


# In[28]:


#Export data
dataset.to_csv(r"D:\Uber trip dataset analysis(AK)\Excel data\uber-raw-data-sep14-clean.csv",index = False)


# In[ ]:





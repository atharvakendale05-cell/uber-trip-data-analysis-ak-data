#!/usr/bin/env python
# coding: utf-8

# In[2]:


#import libraries
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns


# In[3]:


#data load
dataset=pd.read_csv(r"D:\Uber trip dataset analysis(AK)\Excel data\uber-raw-data-sep14-clean.csv")


# In[3]:


dataset.head(2)


# In[4]:


#Most pickup day and less pickup day wise AM_PM
plt.figure(figsize=(10,6))
sns.countplot(x = "Day of name",data = dataset,hue="AM/PM")
plt.title("Most pickup day and less pickup day")
plt.ylabel("Count of figures")
plt.savefig(r"D:\Uber trip dataset analysis(AK)\EDA Image\Most pickup day and less pickup day wise AM_PM")
plt.show()


# In[5]:


#Most Pickup Time Slot
sns.histplot(x='Hour',data=dataset,bins=[i for i in range(0,24)])
plt.title("Most Pickup Time Slot")
plt.savefig(r"D:\Uber trip dataset analysis(AK)\EDA Image\Most Pickup Time Slot")
plt.xticks([i for i in range(0,24)])
plt.figure(figsize=(13,6))
plt.show()


# In[6]:


#AM PM Pickuptrend
x=dataset['AM/PM'].value_counts().index
y=dataset['AM/PM'].value_counts().values
plt.pie(y,labels=x,autopct="%0.2f%%",radius=0.9)
plt.title("AM/PM Pickup Trend")
plt.savefig(r"D:\Uber trip dataset analysis(AK)\EDA Image\AM PM Pickuptrend.jpg")
plt.show()


# In[7]:


#Date vise pickup trend
x = dataset['Day'].value_counts().index
y = dataset['Day'].value_counts().values
temp = pd.DataFrame({"Day":x, "Count of Pickup":y}).sort_values(by="Day")
plt.figure(figsize=(10,6))
sns.lineplot(x='Day',y="Count of Pickup",data=temp,marker = "o",mfc="black")
plt.xticks([i for i in range(1,31,1)])
plt.title("Date vise pickup trend(SEP)")
plt.grid(axis="x")
#plt.savefig(r"D:\Uber trip dataset analysis\EDA Image\Date vise pickup trend.jpg")
plt.show()


# In[8]:


#Most pickup day and less pickup day 
plt.figure(figsize=(10,6))
sns.countplot(x = "Day of name",data = dataset)
plt.title("Most pickup day and less pickup day")
plt.ylabel("Count of figures")
#plt.savefig(r"D:\Uber trip dataset analysis\Most pickup day and less pickup day.jpg")
plt.show()


# In[ ]:


#hotspot location
sns.scatterplot(x = "Lat" ,y = "Lon" ,data=dataset)
plt.title("Hotspot Location")
#plt.savefig(r"D:\Uber trip dataset analysis\EDA Image\Hotspot location.jpg")
plt.show()


# In[11]:


#Dashboard
plt.figure(figsize=(40,20))
#1st graph
plt.subplot(2,3,1)            #(no of rows, no of columns, graph no)
sns.scatterplot(x = "Lat" ,y = "Lon" ,data=dataset)
plt.title("Hotspot Location",fontsize=20)

#2nd graph
plt.subplot(2,3,2)
sns.countplot(x = "Day of name",data = dataset)
plt.title("Most pickup day and less pickup day",fontsize=20)
plt.ylabel("Count of figures")

#3rd graph
plt.subplot(2,3,3)
x = dataset['Day'].value_counts().index
y = dataset['Day'].value_counts().values
temp = pd.DataFrame({"Day":x, "Count of Pickup":y}).sort_values(by="Day")
sns.lineplot(x='Day',y="Count of Pickup",data=temp,marker = "o",mfc="black")
plt.xticks([i for i in range(1,31,1)])
plt.title("Date vise pickup trend(SEP)",fontsize=20)
plt.grid(axis="x")

#4th graph
plt.subplot(2,3,4)
x1=dataset['AM/PM'].value_counts().index
y1=dataset['AM/PM'].value_counts().values
plt.pie(y1,labels=x1,autopct="%0.2f%%",radius=0.9)
plt.title("AM/PM Pickup Trend",fontsize=20)

#5th graph
plt.subplot(2,3,5)
sns.histplot(x='Hour',data=dataset,bins=[i for i in range(0,24)])
plt.title("Most Pickup Time Slot",fontsize=20)
plt.xticks([i for i in range(0,24)])

#6th graph
plt.subplot(2,3,6)
sns.countplot(x = "Day of name",data = dataset,hue="AM/PM")
plt.title("Most pickup day and less pickup day",fontsize=20)
plt.ylabel("Count of figures")

plt.suptitle("Uber Trips Data Analysis",fontsize=30)
plt.savefig(r"D:\Uber trip dataset analysis(AK)\DashBoard\Uber Trips Data Analysis")
plt.show()





# In[ ]:





import pandas as pd
# data frame 
# data = {
#     'Name': ['Divya', 'Arjun'],
#     'Age': [14, 15],
#     'Marks': [92, 88]
# }
# df = pd.DataFrame(data)
# print(df)


# df=pd.DataFrame([[1,2,3],[4,5,6],[7,8,9]])
# print(df)

# TP ADD COLUMN  ROW TITLE 
# df=pd.DataFrame([[1,2,3],[4,5,6],[7,8,9]],columns=['A','B','C'],index=['x','y','z'])
# print(df)
# print("head\n",df.head(2))
# print("\n")
# print("tail:\n",df.tail(2))
# print("\n")
# print("column\n",df.columns)
# print("\n")
# print("index :",df.index)
# print("\n")
# print("index to list\n",df.index.tolist())
# print("\n")
# print("info:\n",df.info())
# print("\n")
# print("describe:\n",df.describe())
# print('\n')
# print("unique\n", df.nunique())
# print("nunique specific column:\n",df['A'].nunique())
# print("unique specific column:\n",df['A'].unique())
# print("shape\n",df.shape)
# print("shape\n",df.size)



# LOADING DATA FRAME FROM FILES 
# IN READ_CSV
# eg1
# coffee = pd.read_csv('./warmup-data/coffee.csv')
# print('read_csv\n',coffee)
# print(type(coffee))
# print('\n')


# IN READ_JSON
# c = pd.read_json("C:\\STORAGES\\STUDIES\\python_coding\\warmup-data\\divya.json")
# print('read_json\n',c.to_string())
# print(type(c))
# print('\n')


# IN EXCEL
# info = pd.read_excel('C:/Users/divya/Downloads/data.xlsx')
# print(info.to_string())
# print(info)

# ACCESSING DATA FOR PANDA
# coffee = pd.read_csv('./warmup-data/coffee.csv')
# print('read_csv\n',coffee)
# print(coffee.head())
# print(coffee.head(6))
# print('\n')
# print(coffee.tail(4))
# print(coffee.sample(5))
# print(coffee.sample(5,random_state=1))
# print(coffee.loc[4:7,['hi','vbbhn']])
# print(coffee.iloc[4:6,[0,2]])
# coffee.index=coffee['hi']
# print(coffee.iloc[0:5,[0,2]])  
# print(coffee.index)
# coffee.loc[1:3,'vbbhn']=10
# print(coffee)

# SORTING
# print(coffee.sort_values(['vbbhn','hir']))
# print(coffee.sort_values(['vbbhn','hir'],ascending=False)) 


# ITERATING
# for index, row in coffee.iterrows():
#     print(index, row)

# FILTERING DATA
# print(coffee.tail())
# print(coffee.loc[coffee['vbbhn']>300,['hi']] )

# FILTERING DATA WITHOUT LOC 
# print(coffee[coffee['vbbhn']>300][['hi']])

# a=coffee[(coffee['vbbhn']>300)&(coffee['hir']=='juice')]
# print(a)
#  WANT A SPECIFIC SAME NAME
# a=coffee[(coffee['hir']=='soup')]
# print(a)
# or 
# print(coffee[coffee['hir'].str.contains('soup|juice',case=False)])
# QUERY FUNCTION 
# print(coffee.query('hi=="monday"and hir=="soup"'))

# REMOVING AND ADDING
# coffee['price']=4.99
# print(coffee.to_string())
# import numpy as np
# coffee['newprice']=np.where(coffee['hir']=='soup',3.99,9.88)
# print(coffee.head)

# //// handling missing data/////
df=pd.read_csv("pandas_missing_data.csv")
print(df)
print(type(df.day[0]))
# # //MAKING THE DAy  AS INDEX
df.set_index('day',inplace=True)
print(df)
# # FILLNA ---means(ITS FILLS ALL THE NaN)
# # FILL ALL NAN IN ONE SPECIFIC VALUE
new_df=df.fillna(0)
print(new_df)
# # //FILLNA USING COLUMN NAMES IN DICT
new_df=df.fillna({'temperature':0,
                  'windspeed':0,
                  'event':'no event'})
print(new_df)
# # /// "ffill" ---> IT COPIES THE VALUE FROM ABOVE
# new_df=df.fillna(method="ffill")
# print(new_df)
# # /// "bfill"----> IT COPIES THE VALUE FROM BELOW
# new_df=df.fillna(method="bfill")
# print(new_df)
# new_df=df.fillna(method="ffill",limit=1)
# print(new_df)



# # /////INTERPOLATE////
# # calculate the missing value
new_df=df.interpolate()
print(new_df)


# # ///DROPNA////
another_new=
import pandas as pd   
import numpy as np
import matplotlib.pyplot as plt   
from sklearn import linear_model
df=pd.read_csv("ml homeprice(eg1).csv")
print(df)
plt.xlabel('area',color='black')
plt.ylabel('price')
# plt.plot(df.area,df.price,color='pink',marker='.')
# plt.show()
# plt.xlabel('area')
# plt.ylabel('price')
plt.scatter(df.area,df.price,color='red',marker='.')
# # plt.show()
reg=linear_model.LinearRegression()
reg.fit(df[['price']],df.area)
predict_area=reg.predict([[628715.75342466]])
print("the predicted area of [628715.75342466]=",predict_area)
# print("hello")
reg.fit(df[['area']],df.price)
predicted_price = reg.predict([[3300]])
print("Predicted price for 3300 sq.ft =", predicted_price)
predict_whole_prices=(reg.predict(df[['area']]))
print("prediction for whole price",predict_whole_prices)
plt.scatter(df.area,df.price,color='red',marker='.')
plt.plot(df.area,predict_whole_prices,color='yellow',marker='.')
plt.show()
print("cost function")
for actual, predicted in zip(df.price,predict_whole_prices):
  print(actual,"-",predicted,"=",actual-predicted)


# NEW CSV FILE AREA PREDICTION
# d=pd.read_csv("ml home area predict.csv")
# print(d.head)
# p=(reg.predict(d))
# print(p)
# d['prices']=p
# print(d.head)
# predicted_price2= reg.predict([[3200]])
# print('predicted price2=',predicted_price2)
# print(d.to_csv('ml_prediction.csv'))
# plt.xlabel('area')
# plt.ylabel('price')

# ////////////LINEAR REGRESSION //////////////
# plt.scatter(df.area,df.price,color='red',marker='.')
# plt.plot(df.area,reg.predict(df[['area']]),color='yellow',marker='.')

# plt.show()



# reg.fit(df[['price']],df.area)
# predict_area=reg.predict([[628715.75342466]])
# print("the predicted area of [628715.75342466]=",predict_area)
# print("hello")
# print(reg.coef_)

# print(reg.intercept_)
# print(0.0070583*628715.75342466+(-1138.4957721406317))




# df2=pd.read_csv("ml home area predict.csv")
# print(df2)

# plt.scatter(3300, predicted_price)
# plt.show()




# ➤ PREDICTION IN REGRESSION (Eg 2)
# ➤ Hrs & Score Prediction
# df=pd.read_csv("ml study hr and score.csv")
# print(df)
# reg=linear_model.LinearRegression()

# reg.fit(df[['hr']],df.score)
# predicted_score=reg.predict([[6.4]])     
# print(predicted_score)
# print(reg.coef_)
# print(reg.intercept_)
# # 6.4 hr is 100.12 score

# # reg.fit(df[['score']],df.hr)
# # predicted_hr=reg.predict([[100.12]])
# # print(predicted_hr)
# #  100.14 is [6.04787363]


# ///MULTI LINEAR REGRESSION/// 
# ///DATA PREPROCESSING////
# import math
# df=pd.read_csv("multi LR (eg3).csv")
# print(df)
# # //FINDING THE MISSING VALUE WITH HELP OF MEDIAN///
# median_bedrooms=math.floor(df.bedrooms.median())
# print(median_bedrooms)

# # # # /// REPLACE THE MEDIAN VALUE IN O VALUE///
# df.bedrooms=df.bedrooms.fillna(median_bedrooms)
# print(df)
# reg=linear_model.LinearRegression()
# reg.fit(df[['area','bedrooms','age']],df.price)
# # print("coef",reg.coef_)
# # print(reg.intercept_)
# predict_price=reg.predict([[3000,4.0,15]]) 
# print(predict_price)
# print((137.25)*(3000)+(-26025.)*( 4.0)+(-6825.)*(15)+383724.9999999998)


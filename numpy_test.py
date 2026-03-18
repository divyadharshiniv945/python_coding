import numpy as np
# a=np.array([1,2,3],dtype='int32')
# b=np.array([[4,5,6],[3,4,6]])
# print(b.ndim)
# print(a.ndim)
# print(a*b)
# print(b.shape)
# print(a.shape)
# print(b.dtype)
# print(a.dtype)
# print(b.size)
# print(a.size)
# print(a.itemsize)
# print(b.itemsize)


# specific element
# a=np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# print(a[1,5])



# fancy like ->[start : end: step]
# a=np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# print(a[0,1:-1:3])


# modify the element
# a[1,5]=20
# print(a)



# mosify the column
# a[:,2]=[9,9]
# print (a)







# 3 d modify element
# b=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
# b[0,1,1]=5
# print(b)

# 3d modify element eg 2
# b=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
# b[:,1,:]=[[9,9],[8,8]]
# print(b)

#  initiallizing differ types of array 
# zeroes 0's
# b=np.zeros((2,3),dtype='int8')
# print(b)

#   initiallizing differ types of array 
# ones 1's
# b=np.ones((2,3,4))
# print(b)

#   initiallizing differ types of array 
# full
# b=np.full((2,3),99,dtype='int8')
# print(b)

#   initiallizing differ types of array 
# full_like
# a=np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# b=np.full_like(a,3)
# print(b)



# ramdom decimal numbers
# print(np.random.rand(29,3,4))

# random with sample eg a 
# a=np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# print(np.random.random_sample(a.shape))


# random numbers in int
# print(np.random.randint(99))
# print(np.random.randint(7,size=(3,3)))



# repeating 
# a=np.array([[1,2,3,4,5]])
# print(np.repeat(a,5,axis=0))



# a=np.ones((5,5),dtype='int32')
# print(a)
# a[1,1:4]=0
# a[3,1:4]=0
# a[2,1:4]=0
# a[2,2:3]=9
# print(a)


# or 

# a=np.ones((5,5),dtype='int32')
# b=np.zeros((3,3),dtype='int64')
# b[1,1]=9
# print(b)
# a[1:-1,1:-1]=b
# print(a)


# basic math
# a=np.array([1,2,3,4])
# print(a+2)
# print(np.sin(a))
# print(np.cos(a))

# linear algebra
# a=np.ones((4,3))
# print(a)
# b=np.full((4,4),2)
# print(b)
# z=np.matmul(a,b)
# print(z)


# a=np.ones((4,3))
# c=np.identity(2)
# print(c)
# print(np.linalg.det(a))

# ?statistic
# stats= np.array([[1,2,3],[4,5,6]])
# print(np.min(stats,axis=0))
# print(np.max(stats,axis=1))
# print(np.sum(stats,axis=0))




# re organize the arrays 
# before=np.array([[1,2,3,4],[5,6,7,8]])
# after=before.reshape((2,4))
# a= before.reshape((2,2,2))
# b=before.reshape((4,1,2))
# print(b)
# print(after)
# print(a)

# vertically stacking vectors
# v1=np.array([1,2,3,4])
# v2=np.array([5,6,7,7])
# print(np.vstack([v1,v2]))
# print(np.vstack([v1,v2,v2,v2,v1,v1]))


# horizontically stacking
# eg1
# h1=np.array([1,2,3,4])
# h2=np.array([5,6,7,7,6,7])
# print(np.hstack([h1,h2]))
# print(np.hstack([h1,h2,h2,h2,h1,h1]))


# eg2
# h1=np.ones((2,4))
# h2=np.zeros((2,2))
# print(np.hstack([h1,h2]))
# print(np.hstack([h1,h2,h2,h2,h1,h1]))


# miscellaneous load data from file 
# genfromtxt
# p = np.genfromtxt("C:\\STORAGES\\STUDIES\\numpy files\\d.csv", delimiter=',')
# p = np.genfromtxt("C:/STORAGES/STUDIES/numpy files/d.csv", delimiter=',')
# p = np.genfromtxt(r"C:\STORAGES\STUDIES\numpy files\d.csv", delimiter=',')
# p = np.genfromtxt(r"C:\STORAGES\STUDIES\numpy files\d.csv", delimiter=',')
# p=np.genfromtxt("C:/STORAGES/STUDIES/numpy files/d.csv", delimiter=',')
# print(p)

# b=np.genfromtxt(r"C:\STORAGES\STUDIES\numpy files\di.csv",delimiter=',')
# print(b)
# print(b.astype('int64'))
# print(b)
# print(b>50)
# print(b>3)
# print(b[b>50])
# a=np.any(b>50,axis=0)
# print(a)
# s=np.all(b>50,axis=0)
# print(s)

# r=(~(b>50 )& (b<100))
# print(r)



# a=np.array([[1,2,3,4,5],
#    [6,7,8,9,10],
#    [11,12,13,14,15],
#    [16,17,18,19,20],
#    [21,22,23,24,25],
#    [26,27,28,29,30]])
# mine
# print(a[2:-2,0:-3])

# u tube
# print(a[2:4,0:2])
# print(a[[0,1,2,3],[1,2,3,4]])
# print(a[[0,4,5],3:5])



# class Solution:
#     def reverseSubmatrix(self, grid, x: int, y: int, k: int):
#         b=np.array(grid)
        
#         b[1,0:3]=b[3,0:3]
#         b[3,0:3]=[5,6,7]
#         print(b)
        
# a=Solution()
# print(a.reverseSubmatrix([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]],1,0,3))


# line graph
import matplotlib.pyplot as plt
import numpy as np
months =np.array(["jan","feb","mar","apr","may","june","july","aug","sept","oct","nov","dec"])
rain=np.array([60,50,75,68,56,83,34,63,95,24,25,100])
plt.plot(months,rain)
plt.show()



# Input: n = 234
# Output: 15 
# Explanation: 
# Product of digits = 2 * 3 * 4 = 24 
# Sum of digits = 2 + 3 + 4 = 9 
# Result = 24 - 9 = 15
# sol

# class Solution:
#     def subtractProductAndSum(self, n: int) -> int:
#         s=int(n)
#         d=[int(digit) for digit in str(s)]
#         add=sum(d)
#         pro=1
#         for number in d:
#             pro*=number
#         result=pro-add
#         return result
# a=Solution()
# print(a.subtractProductAndSum(234))








# binary search 704
# Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1.

# You must write an algorithm with O(log n) runtime complexity.

# Input: nums = [-1,0,3,5,9,12], target = 9
# Output: 4
# Explanation: 9 exists in nums and its index is 4



# class Solution:
#     def search(self, nums: list[int], target: int) -> int:
#         s=nums 
#         l=0
#         r=len(s)-1 
#         while l<=r:
#             mid=(l+r)//2
#             if nums[mid]==target:
#                 return mid
#             elif nums[mid]<target:
#                 l=mid+1
#             elif nums[mid]>target:
#                 r=mid-1
#         return -1

# a= Solution()
# print(a.search([-1,0,3,5,9,12],9))    
# 


# count the negative

# import numpy as np
# class Solution:
#     def countNegatives(self, grid) -> int:
#         b=np.array(grid)
        
        
#         count=0
#         for i in range(0,len(b)):
#             for j in range(0,len(grid[i])):
                
#                 if b[i,j]<0:
#                     count+=1

#         return count
        
            

        
# a=Solution()  
# # print(a.countNegatives([[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]))
# print(a.countNegatives([[3,2],[1,0]]))







# You are given a positive integer n. Determine whether n is divisible by the sum of the following two values:

# The digit sum of n (the sum of its digits).

# The digit product of n (the product of its digits).

# Return true if n is divisible by this sum; otherwise, return false.

 
# class Solution:
#     def checkDivisibility(self, n: int) -> bool:
        
        
#         add=0
#         mul=1
        
#         d=n
#         while n>0:
          
#           digit=n%10
#           add=add+digit
#           mul=mul*digit
#           n=n//10
#           total=add+mul
        
#         if (d%total==0):
#           print(True)
#         else:
#           print(False)
        
       

# a=Solution()
# print(a.checkDivisibility(11))






# class Solution:
#     def peakIndexInMountainArray(self, arr) -> int:
#          a=arr
#          b=max(a)
       
#          for i in range(0,len(a)):
#                 if a[i]>b:
#                     pass
#                 if a[i]==b:
#                     return i
# s=Solution()
# print(s.peakIndexInMountainArray([0,1,0]))



# class Solution:
#     def search(self, nums, target: int) -> int:
        # for i in range(0, len(nums)-1):
        #     for j in range(0,len(nums)-1):
        #        if nums[j]<nums[j+1]:
        #             continue
        #        else:
        #            nums[j],nums[j+1]=nums[j+1],nums[j]
        # return nums
        # l=0
        # r=len(nums)
        # mid=(l+r)//2
        # for i in range(0,len(nums)):
        #     if nums[mid]>target:
        #         r=mid-1
        #     elif nums[mid]<target:
        #         l=mid+1
        #     elif nums[mid]==target:
        #         return mid
        #     else:
        #         return -1
#         for i in range(len(nums)):
#             if nums[i]==nums[target]:
#                 return nums[i]
#             else:
#                 return -1
            
# a=Solution()
# print(a.search([4,5,6,7,0,1,2],0))



# class node:
#     def __init__(self,data):
          
#         self.data=data
#         self.next=None

# def insert_beg(head,data):
#     newnode=node(data)
#     newnode.next=head
#     return newnode
# def traverse(head):
#     current=head
#     while current:
#       print(current.data,end="->")
#       current=current.next
#     print("None")
# c=[1,2,4]
# d=[5,1,3]
# head = None
# for i in c:


#  head = insert_beg(head,i)
# for j in d:
#  head = insert_beg(head, j)


# traverse(head)


# Input: list1 = [1,2,4], list2 = [1,3,4]
# Output: [1,1,2,3,4,4]

# in linked list

# class Solution:
#    def __init__(self,list1):
          
#         self.list1=list1
#         self.next=None
# class node:
#     def mergeTwoLists(self, list1, list2):
#         c=(list1)
#         
#        
#         head=None
#         for i in c:
   
#             head=merge(head,i)
#         return traverse(head)
  

   
# def merge(head,list1) :

#     newnode=Solution(list1)
#     newnode.next=head
#     return newnode
# def traverse(head):
#     s=[]
#     current=head
#     while current:
      
#       s.append(current.list1)
#       current=current.next
    

        
#     for j in range(0,len(s)-1):
#       for k in range(0,len(s)-1):
#                 if s[k]<s[k+1]:
#                     continue
#                 else:
#                     s[k],s[k+1]=s[k+1],s[k]
#     return s
                    



# a=node()
# print(a.mergeTwoLists([1,2,4],[5,1,3]))



# class ListNode:
#     def __init__(self, head, next=None):
#         self.head = head
#         self.next = next
# class Solution:
#     def reverseList(self,head):
        
#         c=head
#         h=None
       
       
      
#         for i in c:
   
#             h=merge(i,h)
#         traverse(h)
# def merge(head,h) :
       
#         newnode=ListNode(head)
#         newnode.next=h
#         return newnode
        

# def traverse(h):
#     s=[]
#     current=h
#     while current:
#         s.append(current.head)
#         current=current.next
#     print(s)

# a=Solution()
# print(a.reverseList([1,2,3,4,5]))

from typing import Optional
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     def reverseList(self, head):
#         prev=None
#         current=head
#         while current!=None:
#             temp=current.next
#             current.next=prev
#             prev=current
#             print(prev)
#             current=temp
#         #     prev=currentcu
#         #     current=current.next
#         print(prev)

# def traverse(self):
#     curr=self.prev
#     while current!=None:
#       print(current.data,end="->")
#       current=current.next
#     print("None")

            
# a=Solution()
# print(a.reverseList(1))
# print(a.reverseList(2))
# print(a.reverseList(3))



# word1 = ['a','b','c']
# word2 = ['p','q','r']
# for i in range(len(word1)) :
#     print(word1[i]+word2[i] ,end='')



# word1 = "abc"
# word2 = "pqr"        
# a=[] 
# b=[]
# for i in word1:
#         a.append(i)
# for j in word2:
#         b.append(j)
# for k in range(len(a)) :
#         print(a[k]+b[k] ,end='')

    
# class listnode:
#     def __init__(self,val=0,next=None):
#         self.val=val
#         self.next=next
# class solution:
#     def reversekgroup(self,head,k):
#         dummy=listnode(0,head)
#         groupprev=dummy
#         while True:
#             kth=self.getkth(groupprev,k)
#             if not kth :
#                 break
#             groupnext=kth.next
#             prev=kth.next
#             curr=groupprev.next
#             while curr!=groupnext:
#                 temp=curr.next
#                 curr.next=prev
#                 prev=curr
#                 curr=temp
#             temp=groupprev.next
#             groupprev.next=kth
#             groupprev=temp
#         return dummy.next
      
#     def getkth(self,curr,k):
#         while curr and k>0:
#             curr=curr.next
#             k-=1
#         return curr
       

# obj = solution()
# # create nodes
# n1 = listnode(1)
# n2 = listnode(2)
# n3 = listnode(3)
# n4 = listnode(4)
# n5 = listnode(5)

# # link them
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5

# # object creation
# obj = solution()

# # call the function
# new_head = obj.reversekgroup(n1, 2)


# num2=[2,5,6]
# num=[1,2,3,0,0,0]
# for i in num:
#     if i==0:
#         num.remove(i)
        
# if i==0:
#     num.remove(i)
#     print(num)

# for j in num2:
#     if j==0:
#         num2.remove(j)
        
# if j==0:
#     num2.remove(j)
#     print(num2)
# total=num+num2
# for l in range(len(total)):
#     for k in range(len(total)-1):
#         if total[k]<total[k+1]:
#             continue
#         else:
#             total[k],total[k+1]=total[k+1],total[k]
#             print(total)
    





 
# num2=[2,5,6]
# num=[1,2,3,0,0,0]
# num1=[]
# for i in num:
#     if i!=0:
#           num1.append(i)
            
       
# total=num1+num2
# print(total)

# total[3],total[3-1]=total[3-1],total[3]
# print(total)



# nums=[2,2,1,1,1,2,2]
# for i in range(0,len(nums)):
#             for j in range(0,len(nums)-1):
#                 if nums[j]>nums[j+1]:
#                     continue
#                 else:
#                     nums[j],nums[j+1]=nums[j+1],nums[j]
    
# n=nums            
                    
# new=[]
# for i in n:
#              counts=n.count(i)
#              new.append(counts)
            

# mx=max(new)
# for j in n :
#         if max(new)==n.count(j):
             
#                print(j)
         

nums=[2,7,11,15]
target=9

l=0
r=len(nums)-1
for i in range(l,r):
    for j in range(l,r):
        add=nums[j]+nums[j+1]
        print(add)
        
        l=j
print(l,r)        

          

























































































































































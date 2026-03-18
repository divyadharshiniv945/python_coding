# a=[]
# print("enter 10 numbers:")
# for i in range(10):
#     num=int(input())
#     a.append(num)
# print(a)

# a=[]
# n=int(input("n:"))
# print("enter the number:")
# for i in range(1,n+1):
#     num=int(input())
#     a.append(num)
# print(a)

# name= "divya"
# print(name[1:-1])


# name="divya dharshini"
# print(name[::-1 ])


# course="python"
# print
# a=[]
# nums=[2,7,11,15]
# position1=nums.index(2)
# position2=nums.index(7)
# print([position1,position2])


# class Solution:
    
#     def twoSum(self):
#         nums=""
#         target=""
#         position1=nums.index(2)
#         position2=nums.index(7)
#         print([position1,position2])
# Solution()

# emc=[]
# emc.append(2)
# emc.append(7)
# emc.append(11)
# emc.append(15)

# nums=emc       
# target="9"

# print(target)
# twoSum()
# class Solution:
#     def reverseWords(self, s: str) -> str:
#         n=str(s)
#         s1="Let's "
        
#         s2="take  "
#         s3="LeetCode "
#         s4="contest "
#         return(f'"{s1[::-1]}{s2[::-1]}{s3[::-1]}{s4[::-1]}"')
# a=Solution()
# print(a.reverseWords("Let's take LeetCode contest"))        



# class Solution:
#     def numberOfSteps(self, num: int) -> int:
#         s=int(num)
        
#         while(s>0):
           
#             if(s%2==0):
#                 s//=2
            
#             else:
#                 s-=1
#         d=[]
#         d.append(s)
        
#         return(len(d))
    
            
            

            
        
# a=Solution()
# print(a.numberOfSteps(14))


# class Solution:
#     def subtractProductAndSum(self, n: int) -> int:
#         s=int(n)
#         d=str(s)
#         p=d.split()
#         return (p)
          
        

# a=Solution()
# print(a.subtractProductAndSum(234))

# import time
# import random

# def loading_effect(text, delay=0.3):
#     for char in text:
#         print(char, end='', flush=True)
#         time.sleep(delay)
#     print()

# def time_travel():
#     print("Initializing Time Machine...")
#     time.sleep(1)
#     loading_effect("Calibrating temporal coordinates...", 0.05)
#     time.sleep(1)
    
#     year = int(input("Enter the year you want to travel to: "))
#     print(f"Locking on to the year {year}...")
#     time.sleep(2)

#     loading_effect("Charging flux capacitor...", 0.07)
#     time.sleep(1)
#     loading_effect("Engaging warp drive...", 0.07)
#     time.sleep(1)

#     print("Time tunnel opening...")
#     for i in range(5, 0, -1):
#         print(f"Entering in {i}...")
#         time.sleep(1)
    
#     print("* BOOM! You have time-traveled *")
#     print(f"You are now in the year {year}.")

#     # Add a fun twist
#     random_event = random.choice([
#         "You meet a future version of yourself!",
#         "You are in a world ruled by robots.",
#         "Dinosaurs are back!",
#         "Everything looks the same... weird.",
#         "You’ve entered a parallel universe!"
#     ])
#     time.sleep(2)
#     print(f"Event: {random_event}")

# # Run the simulation
# time_travel()



import numpy as np
b 
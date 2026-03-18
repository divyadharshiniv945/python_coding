# emc5 (if else0 1st Q
# variable is mark .if mark>35 print pass else printfail

# mark=int(input())
# if(mark>35):
#     print("heyy! pass ayeta ")
# else:
#     print("fail di nee")


# 2nd Q
# variable is income . if income is greater than 7000 scholarship available else not 

# income=int(input("income:"))
# if(income>7000):
#     print("shcolarship is not available")
# else:
#     print("elegible for scholarship")



# leap year or not
# n=int(input())
# if(n%4==0 and n%400==0 and n%100==0):
#     print("leap")
# else:
    # print("not leap year")



# 3rd Q
# get input number check whether it is divisible or not .ifyes then print ,the number is divisible by 3 and 5 else print the number is not divisible by 3 and 5

# num=int(input("Enter a Number:"))
# if(num%3==0 and num%5==0):
#     print("the number is divisible 3 and 5")
# else:
#     print("The number is not divisible by 3 and 5 ")


# emc6 
# 4th q
# get a input for a number and find it is odd or  even

# num=int(input("enter a number:"))
# if(num%2==1):
#     print("odd thaann!")
# elif(num%2==0):
#     print("even thaa!")
# else:
#     print("rendume illa pa")



# 5th Q 
# get a input for score out of 100,  if score is <35 ="poor student"
# if score is greater than 35 but <than 70 ="average student" if score is greater than 70="good student"

# score=int(input("score out of 100:"))
# if(score < 35):
#     print("worstuu")
# elif(score < 70):
#     print("average student")
# elif(score>=70 and score<=100):
#     print("good student")
# else:
#     print("invalid")



#  6th Q
# make the mini calculator . get a two number a and b ,get input  from user whether to add \sub \mult\ div ,if user selects add then add the two number and print the result 

# a=int(input("A:")) 
# operator=input()
# b=int(input("B:"))
# if(operator=='+'):
#     print(a+b)
# elif(operator=='-'):
#     print(a-b)
# elif(operator=='*'):
#     print(a*b)
# elif(operator=='/'):
#     print(a/b)


# 7th Q. get a input  for percentage .only if the percentage is greater than 70 ,get input for ,department and location . then print you are eligible .if not print you are  not eligible

# score=int(input("score:"))
# if(score>=70):
#      name=input("name:")
#      department=input("course:")
#      location=input("place:")
#      print("you are eligible")
# else:
#      print("you are not eligible")



# 8th (nested if)
# get input for salary and age .if salary greater than or equal to 20000 or age less than or equal to 25 ,get input for required loan amount .if not print you are eligible for loan
    
# if required loan amount is less than or equal to 50000 print you are eligeble for loan .if greater than 50000 print maximum loan amount is 5000

# salary=int(input("salary:"))
# age=int(input("age:"))
# if(salary>=20000 or age<=25):
#     loan=int(input("loan:"))
#     if(loan<=50000):
#         print("you are eligible")
#     else:
#         print("maximum loan amount is 50000")
# else:
#     print("you are not eligible")
    


# 9th q 
#    get a input for five marks . add all of it , and find average , if aveage ,mark is less than 35 ."additional class is required "else print "you are good to go "

# a=int(input("a:"))
# b=int(input("b:"))
# c=int(input("c:"))
# d=int(input("d:"))
# e=int(input("e:"))
# total=int(a+b+c+d+e)
# print("a+b+c+d+e:",total)
# average_mark=int(total/5)
# print ("average:",average_mark)
# if(average_mark<35):
#     print("additional class is required")
# else:
#     print("you are good to go")



# for loop 
# print 2 table by using for loop

# for i in range(1,11):
#     print(i,"*2=",i*2)



# for loop eg 1
# get a input for number a and b .print the number between a and b 

# a=int(input("a="))
# b=int(input("b="))
# for i in range(a+1,b):
#     print(i)



# for loop eg2
# print even numbers between 1 to 10 

# for i in range(1,6):
#     print(i*2)



# for loop eg 3
# count the numbers of odd number 1 to 10

# count=0
# for i in range(1,11):
#      if(i%2==1):
#           count=count+1
# print(count)
       

# for loop eg 4
# count the number of odd and even numbers  2 to 10 and print it 



# count=0
# for i in range(1,4):
#  if(i%2==1):
#      count=count+1
# print(count,"for odd")
# count=0
# for i in range(1,4):
#  if(i%2==0):
#      count=count+1
# print(count,"for even") 



# or

# o_count=0
# e_count=0
# for i in range(1,6):
#     if(i%2==1):
#        o_count=o_count+1
#     else:
#         e_count=e_count+1
# print(o_count)
# print(e_count)



# for loop eg5
# count the number which are divisible by 3 and 5; range 1-  100

# count=0
# for i in range(1,101):
#     if(i%3==0 and i%5==0):
#         count=count+1
# print(count)


# for loop eg 6
#     write the program to compute the sum of the first 5 natural numbers


# mine

# for i in range (1,6):
#    a=i+i*2+i*3+i*4+i*5 
#    break
# print(a)

# or

# sum=0
# for i in range (1,6):
#     sum=sum+i
# print(sum)


# for loop eg7
# write a program to read 10 numbers  from the key board and fimd their sum and average 

# mine

# sum=0
# average=0
# for i in range(1,11):
#     sum=sum+i
#     average=int(sum/10)
# print("sum:",sum)
# print("average:",average)
    

# or

# a=[]
# print("enter 10 numbers:")
# for i in range(10):
#     num=int(input())
#     a.append(num)
# print(a)

# sum=0
# average=0
# for i in range(1,11):
#     sum=int(sum+i)
#     average=int(sum/i)
# print("sum:",sum)
# print("average:",average)




  # for loop eg 8
  # write  a program to display n terms of natural numbers and their sum

# a=[]
# n=0
# for i in range(7):
#     num=(n+1)+i
#     a.append(num)
# print(a)
# Sum=0
# for i in range(1,8):
#     Sum=Sum+i
# print(Sum)

# or

# sum=0
# average=0
# n=int(input("n:"))
# print("enter the numbers:")
# for i in range(1,n+1):
#     num=i
#     print(num,end=" ")
#     sum=sum+i
#     average=sum/n
# print("\n sum of terms:",sum)
# print(" average of terms:",average)
   

# write a program to display the cube of the number up to an integer 
# n=int(input("n:"))
# for i in range(1,n+1):
#     num=i
#     print("number is:",num,"and cube of the",num,"is:",num*num*num)



# nested for loop eg
# want output like this 
# for i in range(1,3):
#     print("week:",i )
#     for j in range(1,4):
#         print("   day:",j)
        
    
# 10 q pattern in for loop
# for i in range(5):
#     num="*"*i
#     print(num)
    
  # in nested for loop
# for i in range(1):
#     for j in range(5):
#         num="*"*j
#         print(num)
    
# or

# for i in range(1,5):
#     print()
#     for j in range(1,1+i):
#         j="*"
#         print(j,end="")




#while loop 

# when the while is true then it will be
# infinty in output
#  i=0
# while(i==0):
#     print(i)

#  we need stop it ,then do this 
# when the while is true then it will be
# infinty in output
#  i=0
# while(i==0):
#     print(i)
# i=1

# i=1
# while(i<=10):
#     print(i)
#     i=i+1 





# write a program loop statement to print the following series
# 10,20,30,40,50,60,.....200

# i=10
# while(i<=200):
#     print(i)
#     i=i+10


    # write a program to print first 10 natural numbers in reverse order
# i=10
# while(i>= 1):
#     print(i)
#     i=i-1

# find the factorial of number
# fact=1
# i=int(input())
# n=int(input())
# while(i>=n):
#     fact=fact*i
#     print(i,end="*")
#     i=i-1
# print("=",fact)
       


# list
# insert()

# a=[1,2,3,4,5]
# a.insert(0,11)
# print(a)
# this way only can add the value in nearby places you want, but not modify to replace the any number



# a=[1,2,3,4,5]
# a[0]=11
# print(a)
#  you want to modify specify number   



# list pop()
# a=[1,2,3,4,5]
# a.pop(0)
# print(a)
# remove the particular number


# list extend()
# a=[1,2,3,4,5]
# b=[11,22,33]
# a.extend(b)
# print(a)
# in extend we have give the variable of the add number ,the exend only allows variable


# a=[1,2,3,4,5]
# a.append(22)
# a.append(33)
# print(a)
#  it  can also add the number

# tuple
# a=(1,2,3,4)
# print(a)



# tuple
# a=(1,2,3,4,1)
# print(a)
# it allow duplicate


# tuple
# a=(1,2,3,4,5)
# b=list(a)
# b[0]=2
# print(b)
# we can't modify any values in tuples, but if we want, we should convert tuples to list



# tuple
# a=(1,2,3,4,5)
# b=list(a)
# b.pop(0)
# print(b)
# we can't delete the values the tuples so we have to convert tuple to list



#  set
# it does not allow any duplicate if there it remove it 
# a={1,2,3,4,5,1}
# print(a)


# set modify 
# it does not modify so we can convert set into list
# a={1,2,3,4,5}
# b=list(a)
# b[0]=11
# print(b)



# set
# we can do add in set    
# a={1,2,3,4,5}    
# a.add(6)
# print(a)


# set remove
# a={1,2,3,4,5}
# a.remove(4)
# print(a)
#  it remove what you exactly can delete 


# set pop( )
# a={1,2,3,4,5}
# a.pop()
# print(a)
# it will automatically remove the first value


# course="python"
# print(course.upper())
# c= "DIVYA"
# print(c.lower())
        
  
# course="python"
# print(course.find('h'))

# arithmetic operator
# x=10
# x=x+10
# x+=10
# print(x)
        
        
# operator precedence
# it is basic math operated order bodmas
# parenthesis
# exponent then div
# mult then add or sub

# x=10+3*2**2
# print(x)



# gussing game 


# secret_no=5
# chance_first=0
# chance_last=3
# while(chance_first<chance_last):
#     guess=int(input("guess:"))
#     chance_first+=1
  
#     if guess==secret_no:
#         print("win")
#         break;
# else:
#      print("try")
    

 
# max in list
# python

# n=5
# a=[2,3,6,6,5]
# max_value=max(a)
# second_value=max(a)
# print(second_value)
# a=[2,3,5]
# value=max(a)
# print(value)

# a="chris alan"
# b=a.swapcase()
# print(b)
        
# function 
# eg
# def painter():
#     print("painter")

# painter()




# def painter(msg):
#     print("the message",msg)

# painter("paint my house")
 

#function find odd or even 
# def odd_or_even(n):
    
#     print("n=",n)

#     if(n%2==0):
#         print(" n is even")
#     else:
#         print("n is odd")
  
# n1 = int(input())
# odd_or_even(n1)




# # get a input  whether it is pass or fail and the function odd or even
# #function

# # def pass_or_fail(n):
     
     
#      if(n%2==0):
#             print("n is even")
#      else:
#             print("n=",n," is odd")
#      print("pass or fail:")
#      if(35<=n):
#         print("you are pass")
#      else:
#           print("you are fail")          
                  
# pass_or_fail(int(input("n=")))
    
    
    
# get for a and b and pass it to the function called print funtion callesd num from a to b

# def range1(a):
#     def range2(b): 
#       for i in range(a,b):
#          print(i,end=" ")  
      
    
#     range2(int(input("a=")))
# range1(int(input("b=")))




# set s_username="EMC" s_password create  a function called valliedate  ,if username and password matched the function shoukd return true else false 

# s_sets_username="emc"
# s_password="123"

# uname=(input("uname="))
# password=(input("password="))
# def validate():
#      if(s_sets_username==uname and s_password==password):
#         return True
#      else:
#         return False 
# print(validate())


# (a+b)*c
# get input for a and b and function called add() which should return the sum a and b and multiply thst sum with c


# a=int(input("a="))
# b=int(input("b="))
# c=int(input("c="))
# def add():
     
#      return("(a+b)*c",multiply)

# multiply=((a+b)*c)
# print(add())
     
     

# class goa:
#     name=" divya"
#     drink =" "
#     def party (self):
#         print ("lets party")
#     def beach (self ):
#         print("enjoy")
# ramesh = goa ()
# suresh=goa()
# ramesh.party()
# suresh.beach()
# ramesh.name="ramesh"
# print(ramesh.name)
# print(suresh.name)
# ramesh.drink="yes ramaesh drink"
# print(ramesh.drink)
# suresh.drink="no!, suresh not drink"
# print(suresh.drink)




# swapping the two numbers
# def swap(x,y):
#     t=x
#     x=y
#     y=t
#     print("x=",x)
#     print("y=",y)
# swap(int(input("x=")),int(input("y=")))
    

# # circulate the values
# def rotate(k,n):
#     return k[n:]+k[:n]
# g=[1,2,3,4,5]
# print(rotate(g,2))


 
# class laptop:
#     name=""
#     def line(self):
#         print("------------")
#     def newline(self):
#         print("           ")
#     def ram(self):
#         print("Ram:8gb ram")
#     def price(self):
#         print("price=50,000")
#     def price2(self):
#         print("price=60,000")
#     def price3(self):
#         print("price=80,000")
#     def processor(self):
#         print("processor:12th gen intel core i5")
#     def processor2(self):
#         print("proceesor:ryzen 9")
    
# hp =laptop()
# dell= laptop()
# lenovo=laptop()
# hp.name=("HP LAPTOP:")
# print(hp.name)
# hp.line()
# hp.ram()
# hp.price()
# hp.processor()
# hp.newline()
# dell.name="DELL LAPTOP:"
# print(dell.name)
# dell.line()
# dell.ram()
# dell.price2()
# dell.processor()
# dell.newline()
# lenovo.name="LENOVO LAPTOP:"
# print(lenovo.name)
# lenovo.line()
# lenovo.ram()
# lenovo.price3()
# lenovo.processor2()



# constructor and self keyword 

# class laptop:
#     def __init__(self):
        
#         self.ram=""
#         self.processor=""

#     def display(self):
#         print("ram=",self.ram)
#         print("processor=",self.processor)
        

# dell=laptop()
# hp=laptop() 

# dell.ram="6gb"
# hp.ram="8gb"
# hp.processor="i5"
# dell.processor="i7"

# dell.display()
# hp.display()




# pallindrome in function

# class Solution(object):
#     def __init__(self):
#          self.x=""
    

#     def isPalindrome(self):
      
      
#       if(self.x==self.x[::-1]):
#             print("true")
#       else:
#             print("false")
# a=Solution()
# a.x="121"
# a.isPalindrome()







# class Solution:
#     def addStrings(self, num1: str, num2: str) -> str:
#          x=int(num1)
#          y=int(num2)
         
         
        
#          za = x + y 
        
         
#          return str(za) 
    
# class Solution:
#     def addDigits(self, num: int) -> int:
        
#         x=int(num)
#         if(x==38):
#            xa=str(x)
#            xa1=xa[0]
#            xa2=xa[1]
#            n1=int(xa1)
#            n2=int(xa2)
#            add=n1+n2
#            b=len(str(add))
#            return b
        
#         if(x==0):
          
#           y=str(0)
#           xc=y.index("0")
        
#           return(xc) 



        
              
       
# a=Solution()
# print(a.addDigits(int(input())))
             
# for i,num in range(2,-1,-1):
    
#   print(x=num)




# change nums in array into digits eg:[12,4,2]-->[1,2,4,2]
# num=[123,3,4]
# s=[int(digit) for n in num for digit in str(n)]
# print(s)


# class and object 
# class goa:
#     name="divya"
#     drink=""
#     def party(self):
#         print ("lets party")
#     def beach(self):
#         print ("enjoying the beach")
# ramesh =goa()
# suresh =goa()
# ramesh.name="g"
# print(ramesh.name)


# class phone():
#     def __init__(self,brand,price,chargertype):
#         self.brand=brand 
#         self.price=price
#         self.chargertype=chargertype
#     def display (self) :
#         print("brand:",self.brand) 
#         print("price:",self.price)
#         print("chargertype:",self.chargertype)
# samsung= phone("samsung","10000","c type")  
# samsung.display()      
 




# class student is class  variabele name ,rigister 


# class student():
#   def __init__(self,registerno, name):
#     self.registerno=registerno 
#     self.name=name
#   def display(self):
#     print ("registerno:",self.registerno)
#     print ("name:",self.name)
# divya=student("2413321058065","divya")
# divya.display()
# bharathy= student("24133210580655","bharathy")
# bharathy.display()



# class calculator():
#   def __init__(self,a,b,add,mul):
#     self.a=a
#     self.b=b
#     self.add=add
#     self.mul=mul
#   def display(self):
#     print("a is",self.a)
#     print("b is",self.b)
#     print("a+b",self.add)
#     print("a*b",self.mul)   
# a=int(input("a="))
# b=int(input("b=")) 
# C=calculator(a,b,a+b,a*b)
# C.display()



# class Solution:
#     def findTheDifference(self, s: str, t: str) -> str:
#         b=str(s)
#         c=str(t)
#         d=set(c)-set(b)
#         return d
# a=Solution()
# print(a.findTheDifference("abcd","abcde"))       


#multiple inheritence
# class dad():
#     def phone(self):
#         print("dads phone")
# class mom():
#     def sweet(self):
#         print("moms sweet")
# class son(dad,mom):
#     def laptop(self):
#         print("sons laptop")
# ram=son()
# ram.laptop()
# ram.phone()
# ram.sweet()





# / super keyword
# y we are using it ?????


# class a():
#     def __init__(self):
#         print("a")  
    
#     def display(self):
#         print("dads phone")
# class b(a):
#     def __init__(self):
#        print("b")
#     def display(self):
#         print("moms sweet")


# ob2=b()







# class a():
#     def __init__(self):
#         print("a")  
    
#     def display(self):
#         print("dads phone")
# class b(a):
#      def __init__(self):
#         super().__init__()
    
#         print("b")  
    
#      def display(self):
#         print("moms sweet")
# class c(b):
#      def __init__(self):
#         super().__init__()
#         print("c")  
#      def display(self):
#         print("cccccc")
    
# ob2=c() 






# polimorphism
# def add(a):
#       print(a)
# def add(a=6,b=9):
#     print(a+b)

# add(10,20)





# create a class called animal with a method sound() that prints "animal makes a sound"create a derived class called dog that inherits from animal 
# and overides the sound() method to print "dog barks".creates another derived class called bird that inherits from animal and overides the sound ()
# method to print "birds sing"


# class animal():
#     def nd(self):
       
#         print("animal makes a sound")
#     def nd(self):
        
#         print("hjgvtfcgvghvh ")

# class dog(animal):
#     def sound(self):
#         print("dog barks")
# class bird(dog):
#     def s(self):
#         print("bird sings")
# d1=dog()
# d1.sound()

# d2=bird()
# d2.nd()




# def rec(n):
#        n=4
#        i=0
#        s=0
#        while(i < n):
#           s=i+s
          
#           i=i+1
#           return (s-1)


# what is lambda 
# add= lambda a,b,c:a+b+c
# print(add(2,2,2))


#  /TRICKY QUESIiON
# a=100
# b=100
# print(a == b)
# a=3
# b=3
# print(a == b)





# print(2**3**2) 


# bubble sort
# class Solution:
#     def frequencySort(self, nums):
#         s=nums[:]
#         for i in range(0,len(s)):
#             for j in range(0,len(s)-1):
#                 if s[j] < s[j+1]:
#                    s[j],s[j+1]=s[j+1],s[j]
#         print(s)     


# a= Solution()
# print(a.frequencySort([1,1,2,2,2,3])) 



# class Solution:
#     def mergeTwoLists(self, list1, list2):
#         n1=list1
#         n2=list2
#         print( n1.append(len(n2)))
# a=Solution()  
# print(a.mergeTwoLists([1,2,4],[1,3,4]))   
       

# class Solution:
#     def strStr(self, haystack: str, needle: str) -> int:
#         a=str(haystack)
#         b=str(needle)
#         if b in a:
#             return a.find(b)
#         else:
#             return -1
            
# a=Solution()
# print(a.strStr("sadbutsad", "sad"))            

# class Solution:
#     def searchInsert(self, nums, target):
#      s=nums
#      h=int(target)
     
#      if h  in s: 
#         print(s.index(h))   
#      else:
#          s.append(h)
#          s.sort()
#          print(s.index(h))
        
# a=Solution()
# print(a.searchInsert([1,3,5,6],7))      




# class Solution:
#     def addTwoNumbers(self, l1,l2):
#         b=l1
#         c=l2
#         L1=b[::-1]
#         L2=c[::-1]
#         result="".join(str(d)for d in L1)
#         result1="".join(str(e)for e in L2)
#         tot=int(result)+int(result1)
#         add=str(tot)
#         print(add[::-1])

        
    
# a=Solution()  
# print(a.addTwoNumbers([2,4,3],[5,6,4]))     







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
#     def findClosest(self, x: int, y: int, z: int) -> int:
#         a=z-x
#         b=z-y
#         c=y-z
#         print(a,b)
#         if a<b or a<c:
#             return 1
#         elif a==b:
#             return 0
#         else:
#             return 2

# a=Solution()
# print(a.findClosest(1,5,2))





# n=5

 
# for i in  range(1,n,2):
#     for j in range(1,i,n):
#        print(" ",end = " ")
#     for j in range(1,i+1):
#         print("*",end=" ")
#     for j in range(1,i+1,n):
#         print("*",end=" ")
#     for j in range(1,i,n):
#        print(" ",end = " ")
#     print()
# for i in range(1,n,2):
#     for j in range(1,i+1):
#         print(" ",end = " ")
#     for j in range(1,i,n):
#         print("*",end = " ")
#     for j in range(1,i,n):
#         print("*",end = " ")
#         print(" ",end =" ")
#     print()


    







# num = int(input("Enter a number: "))
# n = num
# power = len(str(n))
# s = 0

# while n > 0:
#     digit = n % 10
#     s = s + (digit ** power)
#     n = n // 10

# if s == num:
#     print("armstrong")
# else:
#     print("not armstrong")










































# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))

# print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")

# ch = int(input("Enter the choice: "))

# if ch == 1:
#     print("Addition of", a, "and", b, "=", a + b)
# elif ch == 2:
#     print("Subtraction of", a, "and", b, "=", a - b)
# elif ch == 3:
#     print("Multiplication of", a, "and", b, "=", a * b)
# elif ch == 4:
#     if b != 0:
#         print("Division of", a, "and", b, "=", a / b)
#     else:
#         print("Error: Division by zero is not allowed")
# else:
#     print("Invalid choice")



# for i in range(0,6):
#     for j in range(0,1):
#         print(i*'*')
# *
# **
# ***
# ****

# for i in range(1,6,2):
#     for j in range(0,1):
#         print(i*'*')
# *
# ***
# *****

   
# for i in range(6,0,-1):
#    for j in range(0,1):
#          print(i*'*')  

# num=6
# for i in range(0,num):
#     for j in range(0,num-i):
#         print(end=" ")
#     for j in range(0,1+i):
#         print("*",end=" ")
#     print()
# for i in range(num,-1,-1):
#     for j in range(0,num-i):
#         print(end=" ")
#     for j in range(0,1+i):
#         print("*",end=" ")
#     print()










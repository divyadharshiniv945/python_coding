#selection sort
#  arr=[4,5,2,3,1]
# for currva in range(len(arr)):
#             pos=currva
#             for j in range(currva+1,len(arr)):
#                 if(arr[pos]>arr[j]):
#                     pos=j
                    
#             arr[pos],arr[currva]=arr[currva],arr[pos]
#             print(arr)



#  singly linked list
# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None 
#     def after_insertion(self,data):
#         newnode=node(data)
#         newnode.next=head
#         return newnode
#     def remove(node):
#         if node is None or node.next is None:
#             print("nod is none and node.next is also none")
#             return
#         node_next=node.next
#         node.next=node.next.next
#         del node_next
#     def traverse(head):
#         current=head
#         while current:
#             print(current.data,end="->")
#             current=current.next
#         print("None")
   
        
# head=None
# head= node.after_insertion(head, 4)
# head= node.after_insertion(head, 3)
# head= node.after_insertion(head, 2)
# head= node.after_insertion(head, 1)
# node.traverse(head)
# node.remove(hea)



# class node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None 


#     def after_insertion(head, data):
#         newnode = node(data)
#         newnode.next = head
#         return newnode

    
#     def traverse(head):
#         current = head
#         while current:
#             print(current.data, end="->")
#             current = current.next
#         print("None")

# head = None
# head = node.after_insertion(head, 4)
# head = node.after_insertion(head, 3)
# head = node.after_insertion(head, 2)
# head = node.after_insertion(head, 1)

# node.traverse(head)




# def mergesort(arr):
#     if len(arr)>1:
#         mid=len(arr)//2
#         left=arr[0:mid]
#         right=arr[mid:]
#         mergesort(left)
#         mergesort(right)
#         fp=rp=lp=0
#         while len(left)>lp and len(right)>rp:
#             if left[lp]<right[rp]:
#                 arr[fp]=right[rp]
#                 rp+=1
#             else:
#                 arr[fp]=left[lp]
#                 lp+=1
#             fp+=1
#         while len(left)>lp:
#                 arr[fp]=left[lp]
#                 lp+=1
#                 fp+=1
#         while len(right)>rp:
#                 arr[fp]=right[rp]
#                 rp+=1
#                 fp+=1
# arr = [38, 27, 43, 3, 9, 82, 10]
# mergesort(arr)
# print( arr)



# insertionn sort
# arr=[1,5,3,6,4]
# for i in range(1,len(arr)):
#     for j in range(i,0,-1):
#         if arr[j]>arr[j-1]:
#             continue
#         else:
#             arr[j],arr[j-1]=arr[j-1],arr[j]
# print(arr)
        



# class treenode:
#     def __init__(self,data):
#         self.data=data
#         self.children=[]
# class tree:
#     def __init__(self):
#         self.root=None
#     def add(self,data,parent=None):
#         node=treenode(data)

#         if self.root is None:
#             self.root=node
#             return
#         parentnode=self.findnode(parent,self.root)
#         if not parentnode :
#             print("parentnode is not found")
#             return
#         parentnode.children.append(node)
#     def findnode(self,data,node):
#         if node.data==data:
#             return node
#         for child in node.children:
#             nodefound=self.findnode(data,child)
#             if nodefound:
#               return nodefound 
#         return None

        
        
# tre=tree()
# tre.add(5)
# tre.add(6,5)
# tre.add(7,6)
# tre.add(8,7)
# print(tre.root.data)                # 5
# print(tre.root.children[0].data)    # 6
# print(tre.root.children[0].children[0].data)  # 7
# print(tre.root.children[0].children[0].children[0].data)



# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.children = []
        

#     @staticmethod
#     def add(root, data, parent=None):
#         newnode = Node(data)
#         if root is None:
#             return newnode
#         parentnode = Node.findnode(root, parent)
#         if not parentnode:
#             print("Parent node not found")
#             return root
#         parentnode.children.append(newnode)
#         return root

#     @staticmethod
#     def findnode(node, data):
#         if node.data == data:
#             return node
            

#         for child in node.children:
#             found = Node.findnode(child, data)
#             if found:
#                 return found
#         return None

#     @staticmethod
#     def traverse(node, level=0):
#         if node is None:
#             return
       
#         print("-> " * level * 2 + str(node.data))
#         for child in node.children:
#             Node.traverse(child, level + 1)
        

# # Example usage
# root = None
# root = Node.add(root, 5)
# root = Node.add(root, 4, 5)
# root = Node.add(root, 6, 5)
# root = Node.add(root, 9, 5)
# root = Node.add(root, 7, 6)

# root = Node.add(root, 8, 9)
# root = Node.add(root, 8, 7)

# Node.traverse(root)

# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# class queue:
#     def __init__(self):
#         self.front=None
#         self.rear=None
#         self.length=0
#     def enqueue(self,element):
#         newnode=node(element)
#         if self.rear is None:
#             self.rear=self.front=newnode
#             return
#         self.rear.next=newnode
#         self.rear=newnode
#         self.length+=1
#     def dequeue(self):
#         if self.isempty():
#             return "queue is empty"
#         temp=self.front
#         self.front=temp.next
#         self.length-=1
#         if self.front is None:
#             self.rear=None
#         return temp.data
#     def peek(self):
#         if self.isempty():
#             return "queue is empty"
#         return self.front.data
#     def isempty(self):
#         return self.length==0
#     def size(self):
#         return self.length
#     def printqueue(self):
#         temp=self.front
#         while temp:
#             print(temp.data,end="->")
#             temp=temp.next
#         print()

# myq=queue()
# myq.enqueue("a")
# myq.enqueue("b")
# myq.enqueue("c")
# myq.printqueue()
# print("peek",myq.peek())
# print("dequeue",myq.dequeue())
# print("queue after deque",end=" ")
# myq.printqueue()
# print(myq.isempty())
# print(myq.size())


# class node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None 


# def after_insertion(head, data):
#         newnode = node(data)
#         newnode.next = head
#         return newnode
# def delete(head):
#      if head is None or head.next is None:
#           return head
#      delnode=head.next
#      head.next=delnode.next
#      del delnode
  
    


    
# def traverse(head):
#         current = head
#         while current:
#             print(current.data, end="->")
#             current = current.next
#         print("None")
# arr=[4,3,2,1,5,3]


# mid=len(arr)//2
# print(mid)
# m=arr[mid::]
# print(m)
# head = None
# for i in m:
#  head = after_insertion(head,i )
 

 
# traverse(head)

# # traverse(head)


# HASHMAP
# leetcode 771
# jewels = "aA"
# stones = "aAAbbbb"
# count=0
# for i in jewels:
#     print(i)
#     for j in stones:
#         if i in j:
#             count+=1
# print(count)



# two sum
a=0
if a==0:
    d={}
    diff=3
    p=d[diff]
    print(p)
    
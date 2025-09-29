# # factorial=1
# # n=int(input("Enter the number :"))
# # if n<0:
# #   print("the factorial of the negative number does not exist")
# # elif n==0:
# #   print(1)
# # else:
# #   for i in range(1,n+1): 
# #     factorial=factorial*i
# #     print("the Factorial of the number ",n,"is",factorial)


# def fact(n):
#   if n == 0 or n == 1 :
#     return 1
#   elif n<0 : 
#     return 
#   else:
#     return n * fact(n-1)
# # # x = int(input("enter your number : "))
# # print(fact(x))
# # a=int(input("enter your number:"))
# # b=int(input("enter any number :"))
# # a,b=b,a
# # print(a,b)
# # for j in range(1,6):
# #         print("*"*(j))
# #         for i in range(4,0,-1):
# #                 print("*"*(i-1)) 
# # n=3
# # while n<=7:
# #     print(n)
# # #     n+=1
# # for i in range (1,11):
# #   if i==5:
# #     break
# #   print(i)
# # f=open("file.trying","r")
# # data=f.read()
# # print(data)
# # print(type(data))
# # Python Program to find Inorder
# # successor in Binary Search Tree

# class Node:
#     def __init__(self, x):
#         self.data = x
#         self.left = None
#         self.right = None

# # Function to find leftmost node in
# # subtree with given root.
# def leftMost(node):
#     curr = node
#     while curr.left is not None:
#         curr = curr.left
#     return curr

# def getSucc(root, target):
    
#     # Base Case 1: No Inorder Successor
#     if root is None:
#         return None
     
#     # Base Case 2: root is same as target and 
#     # right child is not empty
#     if root.data == target and root.right is not None:
#         return leftMost(root.right)

#     # Use BST properties to search for 
#     # target and successor
#     succ = None
#     curr = root
#     while curr is not None:
      
#         # If curr node is greater, then it
#         # is a potential successor
#         if target < curr.data:
#             succ = curr
#             curr = curr.left
      
#         # If smaller, then successor must
#         # be in the right child
#         elif target >= curr.data:
#             curr = curr.right
      
#         # If same, the last visited
#         # greater value is the successor
#         else:
#             break

#     return succ

# if __name__ == '__main__':
    
#     # Construct a BST
#     #            20
#     #          /    \
#     #         8      22
#     #       /   \
#     #      4    12
#     #          /  \
#     #         10   14
#     root = Node(20)
#     root.left = Node(8)
#     root.right = Node(22)
#     root.left.left = Node(4)
#     root.left.right = Node(12)
#     root.left.right.left = Node(10)
#     root.left.right.right = Node(14)

#     target = 14
#     succ = getSucc(root, target)
#     if succ is not None: 
#         print(succ.data)
#     else:
#         print("null")
# for i in range(1,6):
#     print("*"*i)
# for j in range(4,0,-1):
#     print("*"*
# for i in range(1,6):
#     print(" "*(6-i)+"*  "*i)
# list=[1,2,3,4,5,6,7,8,9]
# tuple=tuple(list)
# print(tuple)
# print(type(tuple))
# str='hello Riya I love YOU'
# print(str.lower()) 
# def fibonacci(n):
#     if n<0:
#         print("incorrect input")
#     elif n==0 :
#         return 0
#     elif n==1 or n==2:
#         return 1
#     else:
#         return(fibonacci(n-1)+fibonacci(n-2))  
# n=int(input("enter your number:"))
# print(fibonacci(n))

# # x=input("input your value :")
# # reverse=x[::-1]
# # if(x==reverse):
        
# #     print("the value entered is pallindrome:",x)
# # else :
# #     print("the value entered is not pallindrome:",x)
# def fact(n):
#     if n==0 or n==1:
#         return 1
#     elif n<0:
#         return("factorial does not exist")
#     else:
#         return(n*fact(n-1))
# n=int(input("enter your number:"))
# print(fact(n))
# for i in range (1,10):
#     if(i==5):
#         break;
#     print(i)
# for i in range (1,10):
#   if (i==6):
#     continue;
#   print(i)
# n=int(input)
# char=input("enter a character:")
# if (char=='h'):
#     print("namaste")
# elif(char=='f'):
#     print("banjour")
# else:
#     print("invalid input") 
# a=int(input("enter any number:"))
# if(a%2==0):
#     print("the number is even")
# else:
#     print("the number is odd")
# file=open('ABC.txt','r')
# num_words=0
# num_characters=0
# num_lines=0
# for line in file:
#     num_lines+=1
# line=line.strip()
# num_characters+=len(line)
# list=line.split()
# num_words+=len(list)
# file.close()
# print("no.of lines",num_lines)
# print("no.of words",num_words)
# print("no.of lines",num_characters  )
# def zoo(count,new):
#     print(f"there are {count} animals in the zoo")
#     print(f"there is a {new} animal in the zoo")
#  zoo(new="zebra",count="5")
# age=int(input("enter your age"))
# if age>=18 and age<=28 :
#     print("you are eligible")
# else:
#     pass   
# n=int(input("enter your number:"))
# if n>0:
#     print(n)
# import math
# def lcm(a,b):
#     return abs(a*b)
# a=int(input("enter your number:"))
# b=int(input("enter your number:"))
# print("the lcm of two number is:", lcm(a,b))
# import numpy as np
# array=np.random.randint(10,50,5)
# print(array)
# Check if a string is a palindrome
# string = input("Enter a string: ")

# if string == string[::-1]:
#     print("It's a palindrome!")
# else:
#     print("It's not a palindrome!")
# name="hello tanishq hello hello hello"
# print(name.count('hello'))
# print(name.find('hello',5))
# print(name.title())
# print(name.upper())
# print(name.lower( ))
# def fibo(n):
#     if n<0 :
#         return ("incorrect input")
#     elif n==0:
#         return 0
#     elif n==1 or n==2:
#         return 1
#     else:
#         return fibo(n-1)+fibo(n-2)
# x=int(input("enter your number :"))
# for i in range(x):
#   series=fibo(i)
#   print(series)
# for i in range(6,0,-1):
#     print(" "*"*"*i)
# def fact(n):
#     fact=1
#     for i in range(1,):
#      fact=fact*i
# def combination(n,r):
#   ncr=1
#   ncr=[fact(n)]/[fact(r)*fact(n-r)]
#   print(ncr)
# def main():
#    return combination(n,r)
# n=int(input("enter your number:")) 
# r=int(input("enter number:"))   
# for i in range(1,n+1):
#    for j in range(1,n+1):
#       print(main())
# print("welcome to the to-do list")
# check_list=input("enter your task:").split(",")
# task=("enter the task you completed:")
# completed_task=[]
# incompleted_task=[]
# for task in check_list:
#     if (task:=check_list):
#         completed_task.append(task)
#     else:
#         incompleted_task.append(task)
# print("the task you completed: ",completed_task)
# print("the task you not completed: ",incompleted_task)
# for i in range(1,10,2):
#     print(i)

#Loops for strings
# name = "python"
# for i in range(len(name)):
#     print(name[i])
# print("second method :-")
# name = "shubham"
# for i in name:
#     print(i)

#Break and continue statement 
# for i in range(1,20):
#     if i == 5:
#         continue
#     print(i)


# Accept an integer and Print hello world n times

# n = int(input("enter a number: "))

# for i in range(n):
#     print("hello world")

#Print natural number up to n
# n = int(input("enter a number: "))
# for i in range(1,n+1):
#     print(i)

# Reverse for loop. Print n to 1
# n= int(input("enter a number: "))
# for i in range(n,0,-1):
#     print(i)

#Take a number as input and print its table
# n = int(input("enter a number: "))
# for i in range(n,n*10+1,n):
#     print(i)
#Sum up to n terms
# n= int(input("enter a number: "))
# sum=0
# for i in range(1,n+1):
#     sum = sum + i
#     print(f"sum of first {i} natural number is {sum}")

#Factorial of a number
# n= int(input("enter a number: "))
# Fac = 1
# for i in range(1,n+1):
#     Fac = Fac * i
#     print(f"the factorial of {i} is {Fac}")


#Print the sum of all even & odd numbers in a range separately
# n = int(input("enter a number: "))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if i%2 == 0:
#         even = even + i
#     else:
#         odd = odd + i
# print(f"the sum of even and odd number is {even} and {odd}")
#print all the factors of a number 

# n = int(input("enter a number: "))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

#Accept a number and check if it a perfect number or not.
# A number whose sum of factors is equal to the number itself
# Ex - 6 = 1, 2, 3 =

# n = int(input("enter a number: "))
# sum = 0
# for i in range(1,n):
#     if n%i == 0:
#        sum = sum + i
# if sum == n:
#     print("perfect number") 
# else:
#     print("not a perfect number")

#Check wether the number is prime or not
# n = int(input("enter a number: "))

# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         count = count + 1
# if count == 2:
#     print("prime number")
# else:
#     print("not a prime number")

#Reverse a string without using in build functions
# n = input("enter a string: ")
# for i in range(len(n)-1,-1,-1):
#     print(n[i],end="")

#Check string is Pallindrome or not

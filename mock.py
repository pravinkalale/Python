"""Print the reverse number"""

# num = int(input("Enter a Number: "))

# rev = 0

# while num > 0:
#     rem = num % 10
#     rev = rev*10 + rem
#     num = num//10

# print(rev)


"""check palindrome or not"""

# num = int(input("Enter a Number: "))

# rev = 0 
# temp = num

# while num > 0:
#     rem = num % 10
#     rev = rev*10 + rem
#     num = num // 10
    
# if rev == temp:
#     print("Number is palindrome")
# else:
#     print("Number is not palindrome")
    
    
"""Check given number is armstong or not """

# num = int(input("Enter a number: "))

# sum = 0
# temp = num

# while num > 0:
#     rem = num % 10
#     sum = sum + rem**3
#     num = num//10
    
# if sum == temp:
#     print("given number is armstrong")
# else:
#     print("given number is not armstrong")


"""list operations"""

# fruits = ["apple","banana","cherry"]

# fruits.append("orange")
# print(fruits)

# # fruits.clear()
# # print(fruits)

# cnt = fruits.count("apple")
# print(cnt)

# fruits2 = ["apple","kiwi","Mango"]
# list = fruits + fruits2
# print(list)

# print(len(list))

# r = list.index("apple")
# print(r)

# p = list.pop(4)
# print(p)


# list.reverse()
# print(list)

# list = [10,30,20,50,340,30]

# print(min(list))
# print(max(list))
# print(sorted(list))
# print(sum(list))
# x = list.count(30)
# print(x)


"""Factorial program"""

# num = int(input("Enter a Number: "))

# fact = 1

# for i in range(1, num+1):
#     fact = fact * i
    
# print(fact)

"""fabonacci number"""

# def fabonacci(n):
#     a = 0
#     b = 1

#     for i in range(n):
#         print(a)
#         c = a + b
#         a = b
#         b = c
    
# fabonacci(10)

def fact(n):
    if (n ==0 or n==1):
        return 1
    else:
        return n* fact(n-1)
    
print(fact(10))
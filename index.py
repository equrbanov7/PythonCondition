# # # Loops

# # # while loop
# # # for loop

# # # while loop

# # # i = 0
# # # sum = 0

# # # while i < 100:

# # #     if i % 2 == 0:
# # #         sum = sum + i**2
# # #         # sum = sum + i
        
# # #     print(i)
# # #     i = i + 1
# # #     print("Done", sum)
    
    
# # # for loop

# # # for i in range(100): 
# # #     print(i)
    

# # # for i in range(1, 100, 2): 
# # #     print(i)

# # # Big O Notation O(1) - Constant Time


# # # for i in range(1, 100): 
# # #     print(i**2)



# # # for i in range(1, 100): 
    
# # #     for j in range(1, 100):
# # #         print(i**2)
    
    
    
# # # for i in range(1, 100): 
    
# # #     if i == 50:
# # #         break
    
# # #     print(i)
        
        
# # # matrix
# # # int a = 5

# # # for i in range(1, 4):
# # #     for j in range(1, 4):
# # #         print(i, j)
    

# # name = "John Doe"

# # print(name[len(name) - 1])  

# # # for i in range(len(name)):
# # #     print(name[i])
    
# # for char in name:
# #     print(char)
   
   
# # Example 
  
# # 1-dən 10-a qədər ədədləri çap et

# # Cüt ədədləri tap

# # 1-dən N-ə qədər cəmi hesabla

# # Faktorial tap

# # Şifrə düzgün daxil edilənə qədər təkrar soruş

# # Adın hərflərini ayrı-ayrı çap et


# #factorial 

# # a=int(input("Enter a number: "))
# # factorial = 1
# # for i in range(1, a + 1):
# #     factorial *= i
# # print("Factorial of", a, "is", factorial)

# # a=int(input("Enter a number: "))
# # factorial = 1
# # while a > 0:
# #     factorial *= a
# #     a -= 1
# # print("Factorial is", factorial) 

# # for i in range(1,1001):
# #     a=list(str(i))
# #     a=a.reverse()
# #     a=int("".join(a))
# #     a=int(a)
# #     if i==a:
# #         print(i)
        
# n=int(input("ne qeder fibanocci ededleri cap etmek isteyirsiniz: "))
# a=0
# b=1
# for i in range(n):
#     print(a)
#     c=a+b
#     a=b
#     b=c 
        
        

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a)
        a, b = b, a + b
    # return a

# 0 1 1 2 3 5 8 13 21 34 55 89 144

a = int(input("ne qeder fibanocci ededleri cap etmek isteyirsiniz: "))
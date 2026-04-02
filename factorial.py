def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x - 1)
x = int(input("Enter value of x "))
print("Factorial of x = " , factorial(x))

term = lambda x, n: x ** n / factorial(n)

def exp_x (x,n) :
    total = 0
    for i in range(n+1):
        total += term(x,i)
    return total

x = float(input("Enter value of x "))
n = int(input("Enter value of n "))

result =exp_x(x,n)
print("result: " , result )



result = 0

def harmonicrecursive(n):

    global result

    if n == 0:
        return 0

    harmonicrecursive(n-1)

    if n%2 ==1 :
        result += 1/n
    else:
        result -= 1/n






n = int(input("Enter value of n: "))
harmonicrecursive(n)
print(result)
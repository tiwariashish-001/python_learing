def sum(*args):
    total=0
    for i in args:
        total+=i
    return total
def multiply(*args):
    total=1
    for i in args:
        total*=i
    return total
def divide(*args):
    total=1
    for i in args:
        total/=i
    return total
def subtract(*args):
    total=0
    for i in args:
        total-=i
    return total
def average(*args):
    total=0
    for i in args:
        total+=i
    return total/len(args)
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
def power(base,exponent):
    return base**exponent
def square(n):
    return n**2
def cube(n):
    return n**3 
def circle(r=1):
    import math
    return math.pi*r**2,2*math.pi*r

def main():
    print(sum(1,2,3,4,5))
    print(multiply(1,2,3,4,5))
    print(divide(1,2,3,4,5))
    print(subtract(1,2,3,4,5))
    print(average(1,2,3,4,5))
    print(factorial(5))
    print(power(2,3))
    print(square(5))
    print(cube(5))
    print(circle(5))
if __name__=="__main__":
    main()


def f1(num):
    def f2():
     return num*2
    return f2
result=f1(5)
u=result()
print(u)
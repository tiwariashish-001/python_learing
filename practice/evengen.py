def even(limit):
    for i in range(2,limit+1,2):
            yield  i 

for i in even(10):
    print(i)
    
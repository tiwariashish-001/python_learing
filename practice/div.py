def divide(*args):
    total=1
    for i in args:
        total/=i
    return total
if __name__=="__main__":
    print(divide(1,2,3,4,5))
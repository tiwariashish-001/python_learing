n=5
#n=int(input("Enter the size of palindrome: "))
for i in range(1,n+1):
    for j in range(1,n+2-i):
        print(j,end=" ")
        
    for k in range(1,n+1-i):#n+1-i=j
        print(j-k,end=" ")
     
    print()
    print(" "*i,end=" "*i)   


#  1 2 3 4 5 4 3 2 1 
#   1 2 3 4 3 2 1 
#     1 2 3 2 1 
#       1 2 1 
#         1 

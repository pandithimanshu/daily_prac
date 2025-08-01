#pattern Q.no. 24

# (a)
n = 5
space = n//2
mid_row = n//2 +1


for i in range(1,mid_row+1):
    print(' '*space,end='')
    print('* ' * i)
    space -=1
space =(n//2)-1
for i in range(mid_row-1,0,-1):
    print(' '*space,end='')
    print('* ' * i)
    space +=1


        # OR
n = 5
space = n//2
mid_row = n//2 +1

for i in range(1,n+1):
    if i<=mid_row:
        print(' '* space,end = '')
        print("* " * i)
        space -=1
    else:
        print(' ' *(space+2),end ='')
        print('* '*(n-i+1))
        space += 1



  #  Or


n = 5
k =(n//2)+2

for i in range(0,n,2):
    for j in range(0,k+1):
        print(end =' ')
    for j in range(0,i+1):
        print('* ',end = '')
    print()
    k = k-2
k = 3
for i in range(n-2,0,-2):
    for j in range(0,k):
        print(' ',end='')
    for j in range(i,0,-1):
        print('* ',end = '')
    print()
    k = k+2








l =["a","b","c","d","e","f","g","h","i"]

for i in range(5):
    print(f'{l[i]} '*(i+1))


print()
print()
for i in range(5):
    for j in range(i+1):
        print(f'{l[j]} ',end='')
    print()



inp = 5
n = [x for x in range(0,(inp*2)+1,2) if x!= 0]
for i in range(inp):
    for j in range(i+1):
        print(f'{n[j]} ',end ='')
    print()

inp = 5
n = [x for x in range(0,(inp*2)+1,2)]
for i in range(inp):
    for j in range(i+1):
        print(n[i],end='')
    print()
















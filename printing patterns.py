def spacer(n):
    print('\n'*n)


n = 6
for i in range(1,n,2):
    space = (n-i)//2
    print(' '*space,end='')
    print('*'*i)
for i in range(3,0,-2):
    space = (n-i)//2
    print(' '*space,end='')
    print('*'*i)
    space+=1
    

spacer(5)

#numbers pattern
n = 5
space = 4
for i in range(1,n+1):
    print(space*" ",end='')
    for j in range(i,0,-1):
        print(j,end='')
    for j in range(2,i+1):
        print(j,end='')
    print()
    space-=1


spacer(5)


n = 5
space = 0
for i in range(n,0,-1):
    print(" "*space,end='')
    for j in range(0,i):
        print(j+1,end='')
    print()
    space +=1


spacer(5)

n = 3
j = n-1
print(' '*(n)+'*')
for i in range(1,2*n):
    if i>n:
        print(' '*(i-n)+'*'+' '*(2*j-1)+'*')
        j -= 1
    else:
        print(' '*(n-1) +'*'+' '*(2*i-1)+'*')
    if n>1:
        print(' ' *n+'*')




spacer(5)


n = 21
space = n//2
print(space)
maxi = (n//2) +1
bt_space = 0
for i in range(1,n+1):
    if i <= maxi:
        print(' '*space,end= '')
        if i == 1:
            print('*')
            bt_space += 1
        else:
            print('*',' ' *bt_space,'*',sep ='')
            bt_space +=2
         
        space -=1
    
    else:
        
        bt_space -= 2
        space += 1
        print(' '*(space+1),end='')
        if i == n:
            print('*')
            
        else:
            print('*',' '*(bt_space-2),'*',sep ='')
        

        

spacer(5)



n = 5
mid_row = (n//2)+1
space = n//2

for i in range(1,n+1):
    if i<=mid_row:
        print(' '*space,end='')
        print('* '*i)
        space -=1
    else:
        space += 1
        print(' '*(space +1),end='')
        print('* '*((n-i)+1))



spacer(5)


n = 5
mid_row = (n//2)+1
space = n//2
for i in range(1,n+1):
    if i<=mid_row:
        print(' '*space,end='')
        print('*'*i)
    else:
        print(' '*space,end='')
        print('*'*(n+1-i))


spacer(5)



n = 33
mid_row = 5//2 +1

for i in range(1,(n*2)+1):
    if i<=n:
        print(' '*(n-i),end='')
        for j in range(i,0,-1):
            print(j,end='')
        for j in range(2,i+1):
            print(j,end='')
        print()
    else:
        print(' '*(i-n),end='')
        for j in range((n*2)-i,0,-1):
            print(j,end='')
        for j in range(2,(n*2)-i+1):
            print(j,end='')
        print()
    
            

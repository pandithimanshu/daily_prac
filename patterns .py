# q.no. 25 page no: 317
#some modification also included
n = int(input('enter last digit '))
for a in range(1,n+1,2):
    for b in range(1,a+1,2):
        print(b,end =' ')
    print()


#ncert
#Q.no 9 (i)
n = int(input('enter the no of rows'))
for a in range(1,n*2,2):
    if a<=n:
        print(' '*(n-a),end='')
        print('* ' * a,end='')
    else:
        print(' '*(a-n),end ='')
        print('* ' * (n*2-a),end ='')
    print()



# (ii)
space = (n-1)*2
n = int(input('enter the no of rows'))
for i in range(1,n+1):
    print(' '*space,end ='')
    for j in range(i,0,-1):
        print(j,' ',sep='',end='')
    for k in range(2,i+1):
        print(k,' ',sep='',end='')
    print()
    space -=2
#modification reverser also
space = 2
for i in range(i-1,0,-1):
    print(space * ' ',end='')
    for j in range(i,0,-1):
        print(j,' ',sep='',end ='')
    for k in range(2,i+1):
        print(k,' ',sep='',end='')
    print()
    space +=2



#(iii)

n = int(input('enter the no of total rows'))
for i in range(n,0,-1):
    print(' '*(n-i),end='')
    for k in range(1,i+1):
        print(k,end='')
    print()



#(iv)
n = int(input('enter the no of total rows'))
initial_spaces = (n-1)//2
for i in range(1,(n//2)+1):
    
    print(initial_spaces*' ',end='')
    print('*',end='')
    if i!=1:
        for j in range(1,(n//2)+1,2):
            print(' ',end='')
        print('*',end='')
    print()
    initial_spaces -=1
            




#Q.no. : 24 (page no.:333)
#(a)
rows = int(input("enter the total no of rows you want in the pattern"))
mid = (rows+1)//2
for i in range(1,rows+1):
    if i<=mid:
        print(' '*(mid-i),end ='')
        print('* '*i)
    else:
        faltu = i-mid
        print(' '*(i-mid),end ='')
        print((mid-faltu) * '* ',end ='')
        print()

#(b)
highest_stars= int(input('enter the highest no of stars in mid row'))
#upper_part
for i in range(highest_stars+1):
    print(i * '* ')
#lower_part
for i in range(highest_star=-1,0,-1):
    print(i * '* ')




#(c)
total_rows = int(input('enter the total no of rows you want in the pattern'))
mid_row = (total_rows+1)//2
initial_space = mid_row-1
mid_space =0
for i in range(1,total_rows+1):
    if i<=mid_row:
        print((mid_row-i)*' ',end ='')
        print(
        print('* '

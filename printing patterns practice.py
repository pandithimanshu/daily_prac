# pattern practice


n = input('enter the n')
n = int(n)
mid = n//2

for i in range(0,mid+1):
    print(mid*' ',end='')
    for j in range(i):
        print(j*'*')
    mid -=1
mid = 1
for i in range(mid,0,-1):
    print(mid *' ',end='')
    for j in range(i):
        print(j*'*')
    mid +=1

n = 5
print(n)
   
    

print('real program starts.....')

for i in range(1,n+1,2):
    print(' '*((n-i)//2),end='')
    print(i * '*')
for i in range(n-2,0,-2):
    print(' '*((n-i)//2),end='')
    print(i *'*')


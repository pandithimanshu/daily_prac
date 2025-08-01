# generates the sum of the digits of a integer

integer = int(input('enter the integer = '))
sum = 0
for i in range(len(str(integer))):
    sum += integer%10
    integer = integer//10
print('sum = ',sum)

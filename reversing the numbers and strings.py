

def reverser_num():
    n = input("enter the number:\n")
    lenght = len(n)
    n = int(n)
    new_number = 0
    for i in range(lenght):
        r = n%10
        new_number += r*(10**(lenght-(i+1)))
        n = n//10
    print(new_number)



def reverser_str():
    n = input('enter the str')
    re = ''
    for i in range(len(n)):
        re += n[len(n)-i-1]

    print(re)


def reverser_str2():
    n = input('enter the string')
    re = ''
    for i in range(len(n),0,-1):
        re += n[i-1]
    return re

result = reverser_str2()
print(result)

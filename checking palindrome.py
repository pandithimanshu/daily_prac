# checking if a input is a palindrome or not

inp = input('enter the data')

def reverser():
    for i in range(0,int(len(inp))):
        if inp[i] != inp[(len(inp)-i-1)]:
            print('it is not a palindrome')
            break
        else:
            continue
    else:
        print('it is a palindrome')
reverser()

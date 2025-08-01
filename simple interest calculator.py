p = input('ENTER THE AMOUNT YOU BORROW\n')
r = input('ENTER THE RATE OF INTEREST/n')
t = input('ENTER THE TIME FOR WHICH YOU BORROW/n')

p,r,t = int(p),int(r),int(t)
interest = (p*r*t)/100
amount_payble = p +interest

result = 'YOU HAVE TO PAY = {}'.format(amount_payble)
print(result)

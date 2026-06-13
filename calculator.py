print('\t\t\t\t\t\t\t Calculator')
NUM1=int(input('Enter first number: '))
NUM2=int(input('Enter second number: '))
print('Chose 1 for addition')
print('Chose 2 for subtraction')
print('Chose 3 for multiplication')
print('Chose 4 for division')
choice=int(input('Enter your choice: '))
match choice:
    case 1:
        print(NUM1+NUM2)
    case 2:
        print(NUM1-NUM2)
    case 3:
        print(NUM1*NUM2)
    case 4:
        print(NUM1/NUM2)


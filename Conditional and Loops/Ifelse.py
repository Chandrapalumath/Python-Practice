friends = ['Sayam', 'Ankit']
family = ['Sumit','Brij']

name = input('Enter the name : ')

if name in friends:
    print('Hii You are from friends',end='')
elif name in family: 
    print('Hii You are from family')
else:
    print('Don\'t know you ')

print(' Done')
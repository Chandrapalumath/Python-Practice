cars = ['ok','ok','ok','ok','ok','faulty','ok']

for status in cars:
    if status == 'faulty':
        print('Stopping the production line')
        # break
        continue

    print(f"This car status is {status}")

cars = ['ok','ok','ok','ok','ok','ok']
for status in cars:
    if status == 'faulty':
        print('Stopping the production line')
        break
    print(f"This car status is {status}")
else:
    print('Loops runs successfully without encountering the break statement')

#^^ In pyhton we do have the else with for the else bloack will run only when the loop run successfully with all the elements with running the break statement

for i in range(5):
    print(i)
else:
    print('Loops executed successfully')

# Finding the prime numbers between a range
for i in range(2,50):
    for x in range(2, i//2 +1):
        if i%x==0:
            break
    else:
        print(f"{i} is a prime number")
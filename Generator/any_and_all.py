list1 = [1,2,3,4,5]

if(any(list1)):
    print('You are not alone!')

if(all(list1)):
    print('All are true')

list1.append(0)

if(all(list1)):
    print('IF any one is false then all are false ')


"""
What all are evaluated to be false

1. 0, 0.0 ...
2. False
3. [],{},() 

another_list = [None]
bool(another_list)  # True
"""
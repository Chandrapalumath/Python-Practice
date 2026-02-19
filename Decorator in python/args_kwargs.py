def add_all(*args): # its an tuple of ienumerable
    print(args)
    return sum(args)

def preety_print(**kwargs):
    for k,v in kwargs.items():
        print(f"For {k} we have {v}. ")

print(add_all(5,7,3,4))

preety_print(username = 'Chandrapal', access_level = 'admin')
## defaultdict
"""
The `defaultdict` never raises a `KeyError`. Instead, it returns the value returned by the function specified when the object was instantiated.
"""

coworkers = [('Rolf', 'MIT'), ('Jen', 'Oxford'), ('Rolf', 'Cambridge'), ('Charlie', 'Manchester')]
alma_maters = {}

for coworker in coworkers:
    if coworker[0] not in alma_maters:
        alma_maters[coworker[0]] = []
    alma_maters[coworker[0]].append(coworker[1])


from collections import defaultdict

coworkers = [('Rolf', 'MIT'), ('Jen', 'Oxford'), ('Rolf', 'Cambridge'), ('Charlie', 'Manchester')]  # Rolf got a master's

coworker_alma_maters = defaultdict(list)  # remember list is a function, returns []

for coworker, place in coworkers:
    coworker_alma_maters[coworker].append(place)

print(coworker_alma_maters['Rolf'])
print(coworker_alma_maters['Anne'])  # []

"""
When you need a dictionary and all keys of that dictionary should be associated with an initial value, use `defaultdict`!

Another example is to initialise places where coworkers work:
"""

my_company = 'WatchGuard'
coworkers = ['Chandrapal', 'Ankit', 'Sayam', 'Suryansh']
other_coworkers = [('Sumit','Google'),('Subodh','Cognizant')]

coworkers_company = defaultdict(lambda: my_company)

for person, company in other_coworkers:
    coworkers_company[person] = company

print(coworkers_company['Sumit'])
print(coworkers_company['Chandrapal'])
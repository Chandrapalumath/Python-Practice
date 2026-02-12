numbers = [0,1,2,3,4]
doubled_numbers = [number * 2 for number in numbers]
print(doubled_numbers)

friends_age = [22,13,19,34]
age_strings_above_18 = [f"Age = {age}" for age in friends_age if age>=18]
print(age_strings_above_18)

friend = input('Enter your friend name: ')
friends = ['Rolf',"Bob","Jen","Charlie","Anne"]
friends_lower = [name.lower() for name in friends]

if friend.lower() in friends_lower:
    print(f"{friend.title()} is one of your friend")

friends = ["Rolf", "ruth","charlie","Jen"]
guests = ["jose","Bob","Rolf","Charlie","michael"]

present_friends = [
    name.title()
    for name in guests
    if name.lower() in [f.lower() for f in friends]
]
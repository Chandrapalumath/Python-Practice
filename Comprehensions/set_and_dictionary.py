frields = ["Rolf","Bob","Jen","Anne"]
time_since_seen = [3,7,15,12]

long_timers = {
    frields[i]: time_since_seen[i]
    for i in range(len(frields))
    if time_since_seen[i]>5
}

print(long_timers)

# the baove thing can be more simplified using 
long_timers = dict(zip(frields,time_since_seen)) # Converting in dictionary
long_timers = list(zip(frields,time_since_seen,[1,2,3,4,5])) # Converting in list
print(long_timers)
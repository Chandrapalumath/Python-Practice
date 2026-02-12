art_friends = {"Rolf","Anne"}
science_friend = {"Jen", "Charlie"}

art_friends.add("Jen")
print(art_friends)
art_friends.add("Jen")
print(art_friends)

art_but_not_science = art_friends.difference(science_friend)
not_in_both = art_friends.symmetric_difference(science_friend)
art_and_science = art_friends.intersection(science_friend)
all_friends = art_friends.union(science_friend)
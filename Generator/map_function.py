friends = ['Rolf','Jose','Randy','Anna','Mary']

friends_lower = map(lambda x:x.lower(), friends)
friends_lower = [friends.lower() for friend in friends]
friends_lower = (friends.lower() for friend in friends)

print(next(friends_lower))

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    @classmethod
    def from_dict(cls, data):
        return cls(data['username'], data['password'])
    
users = [
    {'username': 'rolf', 'password': '123'},
    {'username': 'tecladoisawesome', 'password': 'youaretoo'}
]

users = [ User.from_dict(user) for user in users]
users = map(User.from_dict, users)

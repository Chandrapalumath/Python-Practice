"""
The four most important components in python 
1. .(dot) -> "anything - letters, numbers, symbols... but not newlines
2. - => "one or more of"
3. + => "zero or more of"
4. ? => "zero or one of"


[abc] -> match a,b,c in the complete txt
[a-z]+ -> matched all the word groups having the smaller letters
[A-z]+ 
#[A-z\.]+ -> Matched '.' also eg - 'jo.se'
(com|me) -> matches com and me

"""

import re

email = 'jose@example.com'
expression = '[a-z]+'

matches = re.findall(expression, email)
print(matches)


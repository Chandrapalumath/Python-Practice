# import requests


# MAILGUN_API_URL = "https://api.mailgun.net/v3/sandbox39df2fc76e81442f97596e00fa8c48c0.mailgun.org/messages"
# MAILGUN_API_KEY = 'key-f6d86cb93c79644aa9a4299a7aec3e69-5ba06dbe-0bdd3a4a'

# FROM_NAME = 'Chandrapal'
# FROM_EMAIL = 'banachandrapal999@gmail.com'

# TO_EMAILS = ['banachandrapal999@gmail.com']
# SUBJECT = 'Test e-mail'
# CONTENT = 'Hello, this is a test e-mail'

# print(requests.post(
#     MAILGUN_API_URL,
#     auth=('api', MAILGUN_API_KEY),  # This is Basic Auth
#     data={
#         'from': f'{FROM_NAME} <{FROM_EMAIL}>',
#         'to': TO_EMAILS,
#         'subject': SUBJECT,
#         'text': CONTENT
#     }))

MAILGUN_API_KEY = 'key-f6d86cb93c79644aa9a4299a7aec3e69-5ba06dbe-0bdd3a4a'
import requests
def send_simple_message():
  	return requests.post(
  		"https://api.mailgun.net/v3/sandbox39df2fc76e81442f97596e00fa8c48c0.mailgun.org/messages",
  		auth=("api", MAILGUN_API_KEY),
  		data={"from": "Mailgun Sandbox <postmaster@sandbox39df2fc76e81442f97596e00fa8c48c0.mailgun.org>",
			"to": "Chandrapal Singh Umath <banachandrapal999@gmail.com>",
  			"subject": "Hello Chandrapal Singh Umath",
  			"text": "Congratulations Chandrapal Singh Umath, you just sent an email with Mailgun! You are truly awesome!"})

response = send_simple_message()
print(response.status_code)
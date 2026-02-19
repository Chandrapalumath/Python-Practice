# import time
# while True:
#     time.sleep(2)
#     print('Hello')

import webbrowser

ipt = input()
webbrowser.open("https://google.com/search?q=%s" % ipt)
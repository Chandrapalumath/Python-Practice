from datetime import datetime, timezone, timedelta

print(datetime.now())
print(timezone.utc)
print(timezone.utcoffset)
print(datetime.now(timezone.utc))

today = datetime.now(timezone.utc)
tomorrow = today + timedelta(days=1)
"""
Including `days`, `seconds`, `microseconds`, `milliseconds`, `minutes`, `hours`, and `weeks`.

"""
print(today)
print(tomorrow)

today = datetime.now(timezone.utc)
print(today.strftime('%Y-%m-%d %H:%M'))

user_date = input('Enter the date in YYYY-mm-dd format: ')
user_date = datetime.strptime(user_date, '%Y-%m-%d')  # string parse time

print(user_date)
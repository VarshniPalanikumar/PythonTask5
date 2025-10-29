from datetime import datetime

dt = datetime.now()

extract_dict = lambda d: {'year': d.year, 'month': d.month, 'day': d.day}

print(extract_dict(dt))
import random
import time

def get_random_date(start, end):
    print(f"Printing random date between {start}, and {end}")
    random_generator = random.random()
    dateFormat = '%m/%d/%Y'

    startTime = time.mktime(time.strptime(start, dateFormat))
    endTime = time.mktime(time.strptime(end, dateFormat))

    randomTime = startTime + random_generator * (endTime - startTime)
    randomDate = time.strftime(dateFormat, time.localtime(randomTime))
    return randomDate
print("Random date = " , get_random_date("1/1/2016", "3/2/2018"))

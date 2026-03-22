import schedule
import time

def job():
    print("I'm working...")

schedule.every(1).minutes.do(job)


while True:
    schedule.run_pending()
    print('running')
    time.sleep(10)
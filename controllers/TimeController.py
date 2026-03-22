import datetime
from dateutil.relativedelta import *
class TimeController:
    def __init__(self,time):
        if isinstance(time,datetime.date):
            self.time = time
        else:
            raise Exception('Its not the appropriate instance. Not a datetime.date')
    def get_1_month_date(self):
        month3 = self.time + relativedelta(months=+1)
        return month3
    def get_3_month_date(self):
        month3 = self.time + relativedelta(months=+3)
        return month3
    def get_6_month_date(self):
        month3 = self.time + relativedelta(months=+6)
        return month3
    def get_12_month_date(self):
        month3 = self.time + relativedelta(months=+12)
        return month3
    def get_24_month_date(self):
        month3 = self.time + relativedelta(months=+24)
        return month3

t = TimeController(datetime.date.today())
print(t.get_1_month_date())
print(t.get_3_month_date())
print(t.get_6_month_date())
print(t.get_12_month_date())
print(t.get_24_month_date())


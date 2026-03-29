# 1 from datetime import datetime as dt
#print(dt.now())


# 2 import datetime as dt
# print(dt.now())

#  3 import datetime
#print(now())

# to print the time the of that country
# #tz=pytz.timezone('america/newyork')
# tz=pytz.timezone('asia/kolkata')
# print(dt.now(tz))

# print all the all the time zone name
# print(len(pytz.all_timezones))




# import calendar
# print(calendar.weekday(2003,8,8))



# def leap(y):
#     if y%100==0:
#         if y%400==0:
#          return True
#         else:
#            return False
#     else :
#        if y%4==0:
#           return True
#        else :
#           return False
# print(leap(1900))        
# 
# 
# 
# 
from datetime import datetime ,timedelta
import pytz
# allzone=pytz.all_timezones
# for i in range (len(allzone)):
#     zone=allzone[i]
#     z=pytz.timezone(zone)
#     print(f"zone: {z}now time is:{dt.now(z)}")
a=datetime(2025,9,30,21,49)
d=a+timedelta(days=1)
print(d)
import calendar
print(calendar.weekday(2025,10,8))

Score = input("enter a number!")
Score = int(Score)

if Score >= 90:
    print("GRADE IS A*")
elif Score >= 80 :
    print("GRADE IS A") 
elif Score >= 70:
    print("GRADE IS B") 
else:
    print("FAILED THE OPPORTUNITY TO PASS") 

import datetime
import calendar

today = datetime.datetime.now()
print(today)

print(calendar.calendar(today.year))



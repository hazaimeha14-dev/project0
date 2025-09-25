# إدخال تاريخ الميلاد
birth_day = int(input("Enter the date of birth: "))
birth_month = int(input("Enter the month of birth: "))
birth_year = int(input("Enter year of birth: "))

# إدخال التاريخ الحالي (يدويًا)
today_day = int(input("Enter today's day: "))
today_month = int(input("Enter today's month: "))
today_year = int(input("Enter today's year: "))

# حساب العمر
age = today_year - birth_year

# إذا ما وصل عيد ميلاده في السنة الحالية نطرح سنة
if (today_month, today_day) < (birth_month, birth_day):
    age -= 1

print("date of birth:", birth_day, "/", birth_month, "/", birth_year)
print("the age:", age,"year")

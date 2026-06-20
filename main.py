from datetime import date

birth_date = int(input("Enter your birth day: "))
birth_month = int(input("Enter your birth month: "))
birth_year = int(input("Enter your birth year: "))

final_date = date(birth_year , birth_month , birth_date)
todays_date = date.today()
age = todays_date.year - final_date.year
print(age)
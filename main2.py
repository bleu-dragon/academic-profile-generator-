#ورودی کاربر input 
first_name = input('Enter your first name :')
last_name = input("Enter your last name :")
age = int (input("Enter your ege : "))
field_of_study = input("Enter your Field of study :")
average =float(input("Enter Your Average :"))

# عملکردها و محاسبات  performance
age_monthe = age * 12
first_name = first_name.upper()
last_name = last_name.title()
field_of_study = field_of_study.strip()

#خروجی output
print(first_name, last_name+"\nage= ", age , "\nage monthe = " , age_monthe , "\nfield of study = " , field_of_study , "\naverage = " , average)
print(f"{first_name} {last_name} \nage = {age} \nage monthe = {age_monthe} \nfield of stude = {field_of_study}  \naverage = {average}")
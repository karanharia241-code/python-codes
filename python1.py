name=input("Enter your name: ")
age_str=input("Enter your age: ")
try:
	age=int(age_str)
except ValueError:
	print("Invalid age entered. Use a default age of 25.")
	age=25
print(f"\nHello. {name}")
years_to_100=100-age
print(f"You will be 100 years old in {years_to_100}")

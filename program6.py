def safe_divide():
	print("\n----safe division program----")
	try:
		numerator=int(input("Enter the value of numerator:"))
		denominator=int(input("Enter the value of denominator:"))
		result= numerator/denominator
		print(f"result:{result}")
	except ValueError:
		print(f"ERROR, please enter a valid number")
	except ZeroDivision:
		print(f"ERROR, cannot divided by zero")
	except Exception as e:
		print("Some error occured")
safe_divide()
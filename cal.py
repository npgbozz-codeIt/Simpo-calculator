#Simple calculator
#print(help(input))
import sys
import os
#connecting to the operators path
module_path = os.path.join(os.path.dirname(__file__),"operators")
sys.path.append(module_path)

from addition import additor

user_input1 = int(input("Put your first number here:")) 
print(user_input1)
user_input2 = int(input("Put your second number here:")) 
print(user_input2)
if user_input1 > 0 and user_input2 > 0:
	operator_input=input('Do you want to "ADD","SUBTRACT" OR "MULTIPLY" let me know:')
	print(operator_input)

	if operator_input.lower() == "add":
		sumup= (additor(user_input1,user_input2))
		print(f"This addup to = {sumup}")
	elif operator_input.lower() == "subtract":
		print("subtracted - ")
	elif operator_input.lower() == "multiply":
		print("multiplication *")
	else:
		print("unsupported operator")
else:
	print("please input a number greater than 0 to continue")

#let's build the operator function to run when user specify the operator

# Ask user for input (in lowercase)
from unittest import result


first_name=input("Enter your first name (in lowercase):\n")
surname=input("Enter your surname (in lowercase) \n")

# Convert to titlecase
first_name_title = first_name.title()
username_title =surname.title()

# Join them together
result = first_name_title + " " + username_title

# Display the result
print("Final result: ", result)

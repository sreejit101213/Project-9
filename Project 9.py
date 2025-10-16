

def check_enrollment_age(age):
    """
    Checks a student's age for eligibility in Raj's class (ages 10-20)
    using if-elif-else statements.
    
    Args:
        age (int): The age of the student.
    """
    if age < 10:
        print(f"Age {age}: Not eligible. Students must be at least 10 years old.")
    elif age > 20:
        print(f"Age {age}: Not eligible. Students must be no older than 20.")
    else:  
        print(f"Age {age}: Eligible to enroll.")

age_input_str = input("Please enter the student's age: ")

# Check if the input is a valid positive number using the .isdigit() method
if age_input_str.isdigit():
    age_input_int = int(age_input_str)
    check_enrollment_age(age_input_int)
else:
    print("Invalid input. Please enter a whole number.")

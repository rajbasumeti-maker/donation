def check_eligibility(age):
    # Keep your existing eligibility conditions here
    if age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"

if __name__ == "__main__":
    age = int(input("Enter your age: "))
    result = check_eligibility(age)
    print("eligibility:", result)
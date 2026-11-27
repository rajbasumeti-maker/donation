def check_eligibility(age,weight):
    if age >= 18 and age<=65 and weight >= 50:
        return "Eligible"
    else:
        return "Not Eligible"
if __name__ == "__main__":
    age = int(input("Enter your age: "))
    weight = float(input("Enter your weight in kg: "))
    result = check_eligibility(age, weight)
print("eligibility:", result)
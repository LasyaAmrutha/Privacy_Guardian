from modules.password_checker import check_password_strength


print("================================")
print("     PASSWORD SECURITY CHECKER")
print("================================")

password = input("Enter a sample password: ")

results, strength = check_password_strength(password)


print("\n========== PASSWORD ANALYSIS ==========")


for check, status in results.items():

    if status:

        print(check, ": Passed")

    else:

        print(check, ": Failed")


print("\nPassword Strength:", strength)

print("\n================================")


# ==================================
# PRIVACY GUARDIAN
# COMMAND LINE APPLICATION
# ==================================

print("================================")
print("       PRIVACY GUARDIAN")
print("================================")

print("Welcome to Privacy Guardian!")
print("Your Digital Life. Your Privacy.")
print("Your Control.")

name = input("Please enter your name: ").strip()

print("\nWelcome to Privacy Guardian,", name)

print("\n================================")
print("       PRIVACY ASSESSMENT")
print("================================")


# INPUT VALIDATION FUNCTION

def get_answer(question):

    while True:

        answer = input(question).strip().lower()

        if answer in ["yes", "no"]:

            return answer

        else:

            print("Invalid input! Please enter Yes or No.")


# RISK SCORE

risk_score = 0


print("\nAnswer the following questions with Yes or No.")


# QUESTION 1

q1 = get_answer(
    "\n1. Do you use Two-Factor Authentication? "
)

if q1 == "no":

    risk_score += 1


# QUESTION 2

q2 = get_answer(
    "2. Do you use different passwords for different accounts? "
)

if q2 == "no":

    risk_score += 1


# QUESTION 3

q3 = get_answer(
    "3. Do you regularly check social media privacy settings? "
)

if q3 == "no":

    risk_score += 1


# DISPLAY RESULTS

print("\n================================")
print("          YOUR RESULTS")
print("================================")

print("User Name:", name)

print("Privacy Risk Score:", risk_score, "/ 3")


if risk_score == 0:

    print("Excellent! You follow good privacy habits.")

elif risk_score == 1:

    print("Moderate Risk! Some improvements are needed.")

elif risk_score == 2:

    print("High Risk! Improve your privacy habits.")

else:

    print("Very High Risk! Review all your privacy habits.")


# RECOMMENDATIONS

print("\n========== RECOMMENDATIONS ==========")

if q1 == "no":

    print("- Enable Two-Factor Authentication.")

if q2 == "no":

    print("- Use unique passwords for different accounts.")

if q3 == "no":

    print("- Review your social media privacy settings.")

if risk_score == 0:

    print("- Continue maintaining your good habits.")


print("\nThank you for using Privacy Guardian!")

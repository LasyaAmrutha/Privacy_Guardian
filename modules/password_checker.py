import re


def check_password_strength(password):

    # Store password analysis results

    results = {}

    # 1. Check password length

    results["length"] = len(password) >= 8

    # 2. Check uppercase letters

    results["uppercase"] = bool(
        re.search(r"[A-Z]", password)
    )

    # 3. Check lowercase letters

    results["lowercase"] = bool(
        re.search(r"[a-z]", password)
    )

    # 4. Check numbers

    results["number"] = bool(
        re.search(r"[0-9]", password)
    )

    # 5. Check special characters

    results["special"] = bool(
        re.search(r"[^A-Za-z0-9]", password)
    )

    # Calculate score

    score = sum(results.values())

    # Determine password strength

    if score == 5:

        strength = "Strong"

    elif score >= 3:

        strength = "Moderate"

    else:

        strength = "Weak"

    return results, strength
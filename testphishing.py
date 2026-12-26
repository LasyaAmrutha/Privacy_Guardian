
from testphishing import check_phishing

print("================================")
print("     PHISHING DETECTION")
print("================================")

message = input("Enter a message or URL: ")

results, status = check_phishing(message)

print("\n========== ANALYSIS RESULTS ==========")

print("Status:", status)

if results:

    for result in results:

        print("⚠️", result)

else:

    print("No common phishing indicators detected.")

print("\nAnalysis completed!")

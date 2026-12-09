
import os
import sys

# Get the application directory
app_directory = sys.argv[1]

# Define the required application file
app_file = os.path.join(app_directory, "src", "app.py")

score = 0

# Check 1: Application file exists
if os.path.isfile(app_file):
    score += 40
    print("PASS: Application file exists")
else:
    print("FAIL: Application file is missing")

# Check 2: Required function exists
if os.path.isfile(app_file):
    with open(app_file, "r") as file:
        code = file.read()

    if "def calculate_total" in code:
        score += 30
        print("PASS: Required function exists")
    else:
        print("FAIL: Required function is missing")

    # Check 3: Main function exists
    if "def main()" in code:
        score += 30
        print("PASS: Main function exists")
    else:
        print("FAIL: Main function is missing")

# Generate evaluation report
os.makedirs("reports", exist_ok=True)

with open("reports/evaluation-report.txt", "w") as report:
    report.write("Evaluation Report\n")
    report.write("-----------------\n")
    report.write(f"Final Score: {score}/100\n")

print("Final Evaluation Score:", score)

# Return success or failure
sys.exit(0 if score >= 70 else 1)

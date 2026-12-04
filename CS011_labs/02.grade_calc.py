
print("=== Grade Calculator ===")

sheets = float(input("Sheets score (out of 100): "))
labs = float(input("Labs score (out of 100): "))
midterm = float(input(" Midterm score (out of 100): "))
final = float(input("Final exam score (out of 100): "))


percentage = int ( sheets * 0.05) + (labs * 0.15) + ( midterm *
0.20) + (final * 0.60)

print(f"Your final percentage is: { percentage :}%")



print("=== What Do I Need on the Final? ===")

sheets = float(input("Sheets score: "))
labs = float(input("Labs score: "))
midterm = float(input("Midterm score: "))

final = (60 - (0.05 * sheets) - (0.15 * labs) - (0.20 * midterm)) / 0.60

print(f"You need at least {final:.2f} on the Final to reach 60%.")

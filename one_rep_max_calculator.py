# ==========================================
# One Rep Max (1RM) Calculator
# Author: Abhishek Tomar
# ==========================================

print("=" * 50)
print("      ONE REP MAX CALCULATOR")
print("=" * 50)

athlete = input("Athlete Name: ")
exercise = input("Exercise: ")

weight = float(input("Weight Lifted (kg): "))
reps = int(input("Number of Repetitions: "))

# 1RM Formulas
epley = weight * (1 + reps / 30)
brzycki = weight * (36 / (37 - reps))
lombardi = weight * (reps ** 0.10)

print("\n" + "=" * 50)
print("ESTIMATED ONE REP MAX")
print("=" * 50)

print(f"Athlete : {athlete}")
print(f"Exercise: {exercise}")

print(f"\nEpley Formula   : {epley:.2f} kg")
print(f"Brzycki Formula : {brzycki:.2f} kg")
print(f"Lombardi Formula: {lombardi:.2f} kg")

average = (epley + brzycki + lombardi) / 3

print(f"\nAverage Estimated 1RM: {average:.2f} kg")

print("=" * 50)
print("Train Smart • Lift Strong • Recover Well")
print("=" * 50)
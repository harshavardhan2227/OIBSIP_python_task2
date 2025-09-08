def bmi(weight_kg, height_m):
    return weight_kg / (height_m * height_m)

def category(v):
    if v < 18.5: return "Underweight"
    if v < 25: return "Normal"
    if v < 30: return "Overweight"
    return "Obese"

if __name__ == "__main__":
    w = float(input("Weight (kg): ") or "70")
    h = float(input("Height (m): ") or "1.7")
    v = round(bmi(w, h), 2)
    print(f"BMI: {v} — {category(v)}")
    with open("bmi_report.txt", "w") as f:
        f.write(f"Weight: {w} kg\nHeight: {h} m\nBMI: {v}\nCategory: {category(v)}\n")
    print("Saved bmi_report.txt")

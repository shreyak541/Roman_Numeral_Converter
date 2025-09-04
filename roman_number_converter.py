roman_map = {
    "M": 1000,
    "CM": 900,
    "D": 500,
    "CD": 400,
    "C": 100,
    "XC": 90,
    "L": 50,
    "XL": 40,
    "X": 10,
    "IX": 9,
    "V": 5,
    "IV": 4,
    "I": 1
}

def int_to_roman(num):
    result = ""
    for symbol, value in roman_map.items():
        while num >= value:
            result += symbol
            num -= value
    return result

def roman_to_int(roman):
    i, result = 0, 0
    while i < len(roman):
        if i + 1 < len(roman) and roman[i:i+2] in roman_map:
            result += roman_map[roman[i:i+2]]
            i += 2
        else:
            result += roman_map[roman[i]]
            i += 1
    return result

print("                   Roman Numeral Calculator                 ")
print("------------------------------------------------------------")

choice = input("\n1. Integer → Roman\n2. Roman → Integer\n\nEnter choice: ")

if choice == "1":
    num = int(input("Enter an integer (1 - 3999): "))
    if 1 <= num <= 3999:
        print(f"Roman numeral: {int_to_roman(num)}")
    else:
        print("Error: Enter a number between 1 and 3999.")

elif choice == "2":
    roman = input("Enter a Roman numeral (valid): ").upper()
    print(f"Integer: {roman_to_int(roman)}")

else:
    print("Invalid choice! Please enter 1 or 2.")

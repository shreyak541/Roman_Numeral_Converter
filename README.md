# Roman Numeral Calculator

This Python script converts numbers **between integers and Roman numerals**.

---

## What Are Roman Numerals?

Roman numerals are a numeral system originating from ancient Rome, using letters to represent values:

| Symbol | Value |
|--------|-------|
| I      | 1     |
| IV     | 4     |
| V      | 5     |
| IX     | 9     |
| X      | 10    |
| XL     | 40    |
| L      | 50    |
| XC     | 90    |
| C      | 100   |
| CD     | 400   |
| D      | 500   |
| CM     | 900   |
| M      | 1000  |

---

## How It Works

1. Prompts the user to choose conversion:  
   - Integer → Roman  
   - Roman → Integer  
2. For Integer → Roman:  
   - Validates that the number is between 1 and 3999.  
   - Converts using a mapping of values to Roman symbols.  
3. For Roman → Integer:  
   - Reads the Roman numeral and converts it to an integer using the mapping.  
4. Prints the result or an error message for invalid input.

---

## How to Run

Save the file as `roman_numeral_converter.py` and run it:

```bash
python roman_numeral_converter.py

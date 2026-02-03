def tip_calculator():
    print(''' _____________________
|  _________________  |
| | JO  3.141592654 | |
| |_________________| |
|  __ __ __ __ __ __  |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|''')
    
    print(" ")
    
    print("Welcome to the tip calculator!")
    print(" ")
    
    bill = float(input("What was the total bill? $"))
    people = int(input("How many people to split the bill? "))
    tip = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
    
    total_bill = tip / 100 * bill + bill
    bill_per_person = total_bill / people
    
    print(f"Each person should pay: ${bill_per_person:.2f}")
    
if __name__ == "__main__":
    tip_calculator()
#Define a function that converts a roman numeral string (a) to an integer
a = input("Enter a roman numeral:").upper() #Asks the user to enter a Roman numeral (expects upper case letters)

def roman_to_int(a):
    roman = {'I': 1, 'V': 5, 'X': 10, 'C': 100, 'D': 500}
    int_form = 0 #Running total that will hold the final integer value
    for i in range(len(a)): #Loop over each character position (index) in the input string 'a'
        if i + 1 < len(a) and roman[a[i]] < roman[a[i+1]]: 
            #If there IS a next character AND the current symbol is smaller than the next one
            #We apply the subtractive rule (subtracting from the current value)

            int_form -= roman[a[i]] #Aubtract current symbol's value from the total
        else:
            int_form += roman[a[i]] #Add current symbol's value to the total
    return int_form

print("Integer form of", a, "is", roman_to_int(a))
#153: 1**3 + 2**3 + 5**3 

def armstrong_num(num):
    sum = 0
    total_digit = len(str(num))
    for digit in str(num):
        sum = sum+int(digit)**total_digit

    if sum == num:
        print(f"{num} is an armstrong number")
    else:
        print(f"{num} is not an armstrong number")


num = int(input("Enter a number:"))
armstrong_num(num)
num = int(input("Enter a number: "))
def disarium(number):
    total=0
    digits=str(number)
    for i in range(len(digits)):
        digit=int(digits[i])
        place=i+1
        total=total+digit**place
    if total==number:
        return True
    else:
        return False
if disarium(num):
    print(num, "is a disarium number!")
else:
    print(num, "is not a disarium number.")
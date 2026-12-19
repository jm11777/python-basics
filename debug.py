def factorial(n):
    result = 1

    if n < 0:
        print("Factorial is not defined")
        return 0

    for i in range(n):
        result = result * (i+1)

    return result


number = input("Enter a number: ")

if number.isdigit():
    number = int(number)

    answer = factorial(number)

    print("Factorial of", number, "is", answer)

else:
    print("Please enter a valid number")
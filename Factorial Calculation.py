def factorial(n):
    a = 1
    b = 2                                               ## defining a and b values
    if n == 0:
        print(a)                                        ## the value to give if n is equal to 0
    elif n == 1:
        print(a)                                        ## the value to give if n is equal to 1
    else:
        for _ in range(1,n):
            c = a * b
            a = c
            b = b + 1                                   ## the equation of factorial calculation
        print(c)                                        ## prints the final result
        return(n)
while True:                                             ## Loop to allow repeated input
    try:
        n = int(input("Enter the number you want a Factorial Calculation on: "))
        if n >= 0:
            factorial(n)
        else:
            print("Please enter a positive integer number.")
            continue                                    ## Ask again
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
        continue                                        ## Ask again

    again = input("Do you want to try another number? (yes/no): ").strip().lower()
    if again not in ("yes", "y"):
        print("Goodbye!")                               ## Ask if user wants to try again
        break                                           ## Exit the loop
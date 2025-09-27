def fibonacci(n):
    a = 0
    b = 1                           ## defining a and b
    if n == 1:
        print(a)                    ## values to give if n is equal to 1
    elif n == 2:
        print(a)
        print(b)                    ## values to give if n is equal to 2
    else:
        print(a)
        print(b)
        for _ in range(2, n):
            c = a + b
            print(c)
            a = b
            b = c                   ## the loop to solve fibonacci sequence
    return(n)
while True:                         ## Loop to allow repeated input
    try:
        n = int(input("Enter the number of Fibonacci numbers you want: "))
        if n > 0:
            fibonacci(n)
        else:
            print("Please enter a positive integer number.")
            continue                ## Ask again
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
        continue  ## Ask again
    again = input("Do you want to try another number? (yes/no): ").strip().lower()
    if again not in ("yes", "y"):
        print("Goodbye!")           ## Ask if user wants to try again
        break                       ## Exit the loop
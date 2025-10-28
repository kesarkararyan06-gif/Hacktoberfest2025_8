def fibonacci(n):
    a, b = 0, 1
    print("Fibonacci Series:")
    for i in range(n):
        print(a, end=" ")
        temp = a + b
        a = b
        b = temp

n = int(input("Enter number of terms: "))
fibonacci(n)

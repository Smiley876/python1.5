def fibonacci(n):
    #base case:
    if n <= 1:
        return n
    #recursive case: 
    else:
      return fibonacci(n-1) + fibonacci(n-2)
    

num = int(input("Enter a number: "))
print(f"The {num}th Fibonacci number is: {fibonacci(num)}")

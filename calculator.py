            #Functions
#create add function
def add(a, b):
    return a + b
#create subtract function
def subtract(a, b):
    return a - b
#create multiply function
def multiply(a, b):
    return a * b
#create division function
def division(a, b):
    return a / b

#get 2 numbers as input
num1 = int(input('Enter a number: '))
num2 = int(input('Enter a number: '))

#do calculation & print result
print(f'{num1} + {num2} = {add(num1, num2)}')
print(f'{num1} - {num2} = {subtract(num1, num2)}')
print(f'{num1} * {num2} = {multiply(num1, num2)}')
print(f'{num1} / {num2} = {division(num1, num2)}')

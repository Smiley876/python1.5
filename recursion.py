#create function
def factorial(num):
    if num == 1 or num == 0:
        return 1
    else:
        return num * factorial(num-1) #recursion: function calls itself
    
#get user inpur - number
num = int(input("Enter a number: "))

#print resluts
if num < 0:
    print('You need a poitive number')
else:
    print(f'The factorial of {num} is {factorial(num)}')
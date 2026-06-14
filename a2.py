n=int(input("enter a random number : "))
def cube(num):
    return num*num*num
def my_func(num):
    if num%3==0:
        return cube(num)
    else:
        return False

print(my_func(n))
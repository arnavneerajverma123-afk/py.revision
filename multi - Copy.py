try:
    num1 = int(input("Enter the divident:")) 
    num2 = int(input("Enter the divisor:"))
    numbers = [10, 20, 30]
    print(numbers[5]) 
    result = num1/num2
    print("The quotient is",result)
except ZeroDivisionError:
    print('Divisor shouldnt be 0')
except ValueError:
    print('Please enter valid whole no.')
except:
    print("wrong input")
else:
    print("No exceptions")
finally:
    print("This will excute no matter what")
print("=====================================" \
"      Welcome TO The Number Guessing Game!!" \
"      =====================================")
secrectNo = 35
print("The secrect number is between 1-100")
attempts = 5
attempt = int(input("Enter Guess"))
howclose=secrectNo-attempt
howclose2=attempt-secrectNo
print(howclose)
if (howclose>=1 and 10>=howclose) or (howclose2>=1 and 10>=howclose2):
    print('hot')

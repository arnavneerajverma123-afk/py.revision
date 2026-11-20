print("=====================================" \
"      Welcome TO The Number Guessing Game!!" \
"      =====================================")
secrectNo = 35
print("The secrect number is between 1-100")
attempts = 5
attempt = int(input("Enter Guess"))
howclose=secrectNo-attempt
howclose2=attempt-secrectNo
while attempts!=0:
    attempts -= 1
    print('You have attempts left =',attempts)
    if attempts == 0:
        print('YOU LOSE:(')
    elif 1>= howclose >=10 or 1>=howclose2 >=10:
        print("hot but wrong")
    elif 10>= howclose >=20 or 10>=howclose2 >=20:
         print("warm but wrong")  
    elif 20>= howclose >=30 or 20>=howclose2 >=30:
        print("cold")
    elif 40<=howclose or 40<=howclose2:
        print("cold")
    else:
        print('You WINNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN:):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):)' \
        ':):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):):)')
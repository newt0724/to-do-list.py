# password generator and saving password
print("Konnichiwa, welcome")
import random 
while True:
    num=input('''do you want to make your own password
if yes= "1"
if no= "0"
enter the number= ''')
    if num==1:
     password=input("enter password you want")
    else :
     uppercase1= chr(random.randint(65,77))
     uppercase2= chr(random.randint(77,90))
     lowercase1= chr(random.randint(97,109))
     lowercase2= chr(random.randint(109,122))
     num1= random.randint(0,7)
     num2= random.randint(7,10)
     specialchar1= chr(random.randint(35,39))
     specialchar2= chr(random.randint(42,47))
     print("your password is= ")
     print(f"{uppercase1}{specialchar1}{lowercase1}{num1}{lowercase2}{uppercase2}{specialchar2}{num2}")
     break
     if y
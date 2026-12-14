#Passward with limitation
print("============== *Key Locker* ================")

pass1 = "L123"
attem = 3

while attem > 0:
    print("Your ID : XY00YX")
    pin = input("Enter Your Login Pin  : ")

    if pass1 == pin :
        print("Successful Login....")

    else :
        attem = attem - 1 
        print("'Wrong' Enter Correct PIN you have",attem,"remain Try...")    

        if attem == 0:
            print("'Wrong' You Id lock, try after 24 hr.. ")
    

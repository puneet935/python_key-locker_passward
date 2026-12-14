#Passward with limitation
print("============== *Key Locker* ================")

pin = '789'
attem = 5

while attem > 0:
    print("Your Locker : XY00YX")
    user_pin = input('Insert Your 3 Digit PIN :')
    
    if user_pin == pin:
        print('" Correct PIN "Lock Opned')
        break

    else:
        attem = attem-1
        print('"Wrong PIN" only',attem,'is remaining...' )

    if attem == 0:
        print('Locker is Locked For 24 Hr. Try next After 24 hr...') 




    


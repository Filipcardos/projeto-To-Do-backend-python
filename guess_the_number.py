print("Descubra o número!")

secrete_number = 40
user_number = None

def game(user_number):
    secrete_number = 40
    user_number = None

    while user_number != secrete_number:
        user_number = int(input("\nGave me one number: "))


        if (user_number == secrete_number):
            print("Yes, you got it right.")

        elif (user_number > secrete_number):
            print("it is a bit bigger ")
        
        else:
            sprint("Um pouco mais")
    return 





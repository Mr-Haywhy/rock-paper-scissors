# Getting the player's choice


def get_user_input(valid_choices):

    while True:
        user_choice = input("Enter rock, paper, or scissors: ").lower()
        
        if user_choice in valid_choices:
            break

        print("Oops! That's not a valid move. Please enter rock, paper, or scissors.")

        # if user_choice not in valid_choices:
        #     break
            
        # print("Oops! That's not a valid move. Please try again next time.")
        # exit()

    return user_choice
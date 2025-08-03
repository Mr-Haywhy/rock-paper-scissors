
from game_logic import determine_winner
from player import get_user_input
from computer import get_computer_choice

def welcome_user():
    print("Welcome to Rock, Paper, Scissors!")

welcome_user()



EMOJI_MAP = {
    "rock": "✊",
    "paper": "👋",
    "scissors": "✌️",
}

valid_choices = [
    "rock",
    "paper",
    "scissors"
]





def get_emoji(choice):
    return EMOJI_MAP.get(choice)





def play():
    # Tracks player score and loss
    total_player_score = 0
    total_player_loss = 0

    play_again = "yes"


    while play_again == "yes":
        player_losses = 0
        player_score = 0
        computer_score = 0
            

        # Game continue as long as the player has less than 3 losses
        while player_losses < 3:
            # Getting User choice
            user_choice = get_user_input(valid_choices)
            print(f"You chose: {get_emoji(user_choice)}")

            # Getting computer choice
            computer_choice = get_computer_choice(valid_choices)
            print(f"Computer chose: {get_emoji(computer_choice)}")

            # Game result
            result = determine_winner(user_choice, computer_choice)
            print(result)

            if result == "You win!":
                player_score += 1
            elif result == "You lose!":
                computer_score += 1
                player_losses += 1

            # Checks if player has lost 3 times
            if player_losses == 3:
                print("You lost 3 times. It's game over!")
                break

            print(f"You've won: [{player_score}] | You've lose: [{computer_score}]")

        total_player_score += player_score
        total_player_loss += player_losses

        if player_losses >= 3:
            play_again = input("Do you want to play again? (yes/no): ").lower()
        else:
            play_again = "no"

        print(f"Total Score: \nYou won {total_player_score} games, and \nYou loss {total_player_loss} games.")
    
play()



print("Thank you for playing")

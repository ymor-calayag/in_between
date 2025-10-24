import random

def main():
    new_deck = reset_game()
    start_game(new_deck)

def start_game(deck):
    player_money = 100
    card_one = deck.pop(0)
    card_two = deck.pop(0)

    print(f"Starting money: {player_money}")
    print("=================================")
    
    print(f"Your cards are:")
    print(f"{card_one[0]} of {card_one[1]}")
    print(f"{card_two[0]} of {card_two[1]}")
    
    print("=================================")

    player_money = process_bet(player_money)
    print(f"Current money: {player_money}")
    
    print("=================================")
    dealer_card = dealer_draw(deck)
    print(f"The Dealer drew: {dealer_card[0]} of {dealer_card[1]}")

def process_bet(player_money): 
    while True:
        try:
            player_bet = int(input("How much would you like to bet? "))
        except ValueError:
            print("Please enter a valid number") 
            print("=================================")
            continue  
        
        if player_bet > player_money:
            print("Not enough money!")
            print("=================================")
        elif player_bet <= 0:
            print("Invalid bet!")
            print("=================================")
        else:
            player_money -= player_bet
            return player_money   

def dealer_draw(deck):
    return deck.pop(0)

def player_draw(deck):
    return deck.pop(0)

def evaluate_round(card_one, card_two, dealer_card, player_bet, player_money):
    if card_one <= dealer_card <= card_two:
        print("You won!")
        player_money += player_bet
    elif card_one[0] == card_two[0]:
        print("L for lower, H for Higher")
        prediction = input("Lower or Higher? ")

def reset_game():
    suits = ["spades", "hearts", "diamonds", "clubs"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    deck = []

    for rank in ranks:
        for suit in suits:
            card = (rank, suit)
            deck.append(card)
    
    random.shuffle(deck)
    return deck


if __name__ == "__main__":
    main()
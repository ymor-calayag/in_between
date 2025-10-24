import random

def main():
    new_deck = reset_game()
    start_game(new_deck)

def start_game(deck):
    player_money = 100
    card_one = player_draw(deck)
    card_two = player_draw(deck)

    print(f"Starting money: {player_money}")
    print("=================================")
    
    print(f"Your cards are:")
    print(f"{card_one[0]} of {card_one[1]}")
    print(f"{card_two[0]} of {card_two[1]}")
    
    print("=================================")
    player_money, player_bet = process_bet(player_money)
    print(f"Current money: {player_money}")
    
    print("=================================")
    dealer_card = dealer_draw(deck)
    print(f"The Dealer drew: {dealer_card[0]} of {dealer_card[1]}")
    print("=================================")
    player_money = evaluate_round(card_one, card_two, dealer_card, player_bet, player_money)
    print(f"Current money: {player_money}")


def process_bet(player_money):
    print("B for bet, F for fold")
    player_choice = input("Bet or Fold? ").lower()

    if player_choice == "f":
        player_money -= 1
        player_bet = 0
        return player_money
    else:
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
                return player_money, player_bet  

def dealer_draw(deck):
    return deck.pop(0)

def player_draw(deck):
    return deck.pop(0)

def evaluate_round(card_one, card_two, dealer_card, player_bet, player_money):
    lower_card = min(card_value(card_one), card_value(card_two))
    higher_card = max(card_value(card_one), card_value(card_two))
    
    if lower_card <= card_value(dealer_card) <= higher_card:
        print("You won!")
        player_money += player_bet * 2
    elif card_one[0] == card_two[0]:
        print("L for lower, H for Higher")
        prediction = input("Lower or Higher? ").lower()
        if prediction == "l" and card_value(dealer_card) < card_value(card_one):
            print("You won!")
            player_money += player_bet * 2
        elif prediction == "h" and card_value(dealer_card) > card_value(card_one):
            print("You won!")
            player_money += player_bet * 2
        else:
            print("You lost!")
    else:
        print("You lost")

    return player_money

def card_value(card):
    rank_order = {"A": 1, "J": 11, "Q": 12, "K": 13}
    rank, suit = card
    if rank in rank_order:
        return rank_order[rank]
    else:
        return int(rank)  # only "2"-"10" reach here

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
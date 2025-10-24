import random

def main():
    suits = ["spades", "hearts", "diamonds", "clubs"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    deck = []

    for rank in ranks:
        for suit in suits:
            card = (rank, suit)
            deck.append(card)
    
    random.shuffle(deck)
    print(deck)



if __name__ == "__main__":
    main()
import random


class Card:
    def __init__(self, suit, value, deck):
        self.suit = suit
        self.value = value
        self.deck = deck

        # Determine color automatically
        if suit in ["Hearts", "Diamonds"]:
            self.color = "Red"
        else:
            self.color = "Black"

    def show(self):
        print(f"{self.value} of {self.suit}")

    def discard(self):
        """Discard this card to its deck's discard pile."""
        self.deck.discard(self)


class Deck:
    def __init__(self):
        self.cards = []
        self.discard_pile = []

    def add_card(self):
        """Populate the deck with 52 cards."""
        suits = ["Spades", "Clubs", "Hearts", "Diamonds"]
        values = [
            "Ace", "2", "3", "4", "5", "6", "7",
            "8", "9", "10", "Jack", "Queen", "King"
        ]

        for suit in suits:
            for value in values:
                card = Card(suit, value, self)
                self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        """Draw the top card from the deck."""
        if len(self.cards) > 0:
            return self.cards.pop(0)
        else:
            print("No more cards in the deck!")
            return None

    def discard(self, card):
        """Add a card to the discard pile."""
        self.discard_pile.append(card)

    def draw_hand(self):
        """Create a hand with 7 cards."""
        hand = Hand(self)
        for _ in range(7):
            card = self.draw()
            if card:
                hand.cards.append(card)
        return hand


class Hand:
    def __init__(self, deck):
        self.cards = []
        self.deck = deck

    def draw(self):
        """Draw one card from the deck into the hand."""
        card = self.deck.draw()
        if card:
            self.cards.append(card)

    def show(self):
        print("Hand contains:")
        for card in self.cards:
            card.show()

    def discard_random(self):
        """Discard a random card from the hand."""
        if len(self.cards) > 0:
            card = random.choice(self.cards)
            self.cards.remove(card)
            self.deck.discard(card)

    def discard(self, index):
        """Discard a card by index."""
        if 0 <= index < len(self.cards):
            card = self.cards.pop(index)
            self.deck.discard(card)
        else:
            print("Invalid index.")

deck = Deck()
deck.add_card()
deck.shuffle()

# Draw a hand
hand = deck.draw_hand()
hand.show()

# Draw another card into hand
hand.draw()
print("\nAfter drawing one card:")
hand.show()

# Discard random card
hand.discard_random()
print("\nAfter discarding random card:")
hand.show()

print(f"\nCards in discard pile: {len(deck.discard_pile)}")

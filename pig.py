import random

random.seed(0)


class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0


class Die:
    def roll(self):
        return random.randint(1, 6)


class Game:
    def __init__(self):
        self.player1 = Player("Player 1")
        self.player2 = Player("Player 2")
        self.die = Die()
        self.current_player = self.player1

    def switch_player(self):
        if self.current_player == self.player1:
            self.current_player = self.player2
        else:
            self.current_player = self.player1

    def play_turn(self):
        turn_total = 0

        while True:
            print("\n----------------------")
            print(f"{self.current_player.name}'s turn")
            print(f"Total Score: {self.current_player.score}")
            print(f"Turn Total: {turn_total}")

            choice = input("Roll or Hold? (r/h): ").lower()

            if choice == 'r':
                roll = self.die.roll()
                print(f"Rolled: {roll}")

                if roll == 1:
                    print("Rolled a 1! No points this turn.")
                    return 
                else:
                    turn_total += roll

            elif choice == 'h':
                self.current_player.score += turn_total
                print(f"Held! Added {turn_total} points.")
                print(f"New Total Score: {self.current_player.score}")
                return

            else:
                print("Invalid input. Please enter 'r' or 'h'.")

    def play_game(self):
        while self.player1.score < 100 and self.player2.score < 100:
            self.play_turn()

            if self.current_player.score >= 100:
                print("\n======================")
                print(f"{self.current_player.name} WINS!")
                print("======================")
                break

            self.switch_player()


if __name__ == "__main__":
    game = Game()
    game.play_game()
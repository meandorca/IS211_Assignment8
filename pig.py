import random
import time
import argparse
import threading
import sys

random.seed(0)

class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def decide(self, turn_total):
        pass


class HumanPlayer(Player):
    def decide(self, turn_total, stop_event=None):
        while True:
            if stop_event and stop_event.is_set():
                return 't' 
            choice = input("Roll or Hold? (r/h): ").lower()
            if choice in ['r', 'h']:
                return choice
            print("Invalid input. Enter 'r' or 'h'.")


class ComputerPlayer(Player):
    def decide(self, turn_total, stop_event=None):
        limit = min(25, 100 - self.score)
        if turn_total >= limit:
            print(f"{self.name} chooses to HOLD")
            return 'h'
        else:
            print(f"{self.name} chooses to ROLL")
            return 'r'


class PlayerFactory:
    @staticmethod
    def create_player(player_type, name):
        if player_type == "human":
            return HumanPlayer(name)
        elif player_type == "computer":
            return ComputerPlayer(name)
        else:
            raise ValueError("Invalid player type")
        

class Die:
    def roll(self):
        return random.randint(1, 6)


class Game:
    def __init__(self, p1_type, p2_type):
        self.player1 = PlayerFactory.create_player(p1_type, "Player 1")
        self.player2 = PlayerFactory.create_player(p2_type, "Player 2")
        self.die = Die()
        self.current_player = self.player1
        self.stop_event = threading.Event()  

    def switch_player(self):
        self.current_player = (
            self.player2 if self.current_player == self.player1 else self.player1
        )

    def play_turn(self):
        turn_total = 0

        while True:
            if self.stop_event.is_set():
                return 'time'

            print("\n----------------------")
            print(f"{self.current_player.name}'s turn")
            print(f"Total Score: {self.current_player.score}")
            print(f"Turn Total: {turn_total}")

            choice = self.current_player.decide(turn_total, self.stop_event)
            if choice == 't':  
                return 'time'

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
                return

    def play_game(self):
        while True:
            result = self.play_turn()
            if result == 'time':
                print("\nTime's up!")
                return self.determine_winner()

            if self.current_player.score >= 100:
                print(f"\n{self.current_player.name} WINS!")
                return self.current_player

            self.switch_player()

    def determine_winner(self):
        p1 = self.player1
        p2 = self.player2
        print(f"\nFinal Scores: {p1.name}: {p1.score}, {p2.name}: {p2.score}")
        if p1.score > p2.score:
            print(f"{p1.name} wins by score!")
            return p1
        elif p2.score > p1.score:
            print(f"{p2.name} wins by score!")
            return p2
        else:
            print("It's a tie!")
            return None

class TimedGameProxy:
    def __init__(self, game, duration=60):
        self.game = game
        self.duration = duration

    def play_game(self):
        # Start timer thread
        timer = threading.Thread(target=self._timer)
        timer.start()

        winner = self.game.play_game()
        self.game.stop_event.set()  # timer stops if game ends
        timer.join()
        return winner

    def _timer(self):
        time.sleep(self.duration)
        self.game.stop_event.set()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--player1", choices=["human", "computer"], required=True)
    parser.add_argument("--player2", choices=["human", "computer"], required=True)
    parser.add_argument("--timed", action="store_true")

    args = parser.parse_args()

    game = Game(args.player1, args.player2)

    if args.timed:
        proxy = TimedGameProxy(game)
        proxy.play_game()
    else:
        game.play_game()
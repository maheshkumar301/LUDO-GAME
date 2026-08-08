import random

class Token:
    def __init__(self, token_id):
        self.id = token_id
        self.position = 0
        self.finished = False

class Player:
    def __init__(self, player_id, name):
        self.id = player_id
        self.name = name
        self.tokens = []
        for i in range(4):
            self.tokens.append(Token(i))
        # self.current_position = 0
        self.finished = False

class LudoGame:
    WIN_POSITION = 20
    def __init__(self,player_count):
        self.players = []
        self.finished_players = []
        self.PLAYERS_TO_FINISH = player_count - 1

        for i in range(player_count):
            player = Player(i, f"Player {i + 1}")
            self.players.append(player)
        self.turn = 0

    def roll_dice(self):
        return random.randint(1,6)
    
    def show_tokens(self, player):
        print(f"\n{player.name}'s Tokens:")
        for token in player.tokens:
            if token.position == 0:
                status = "HOME"
            else:
                status = f"Position {token.position}"
            print(f"Token {token.id}: {status}")

    def play(self, player, die):
        print(f"{player.name} rolled {die}")
        # Show player's tokens
        self.show_tokens(player)
        # Find tokens that can move
        movable_tokens = []
        for token in player.tokens:
            # Finished token cannot move anymore
            if token.finished:
                continue
            # Token at home needs 6
            if token.position == 0:
                if die == 6:
                    movable_tokens.append(token)
            # Token already on board
            else:
                if token.position + die <= self.WIN_POSITION:
                    movable_tokens.append(token)
        # No token can move
        if not movable_tokens:
            print("No token can move.")
            if die != 6:
                print("Turn changes.")
            return False
        # Ask player which token
        print("\nChoose a token:")
        for token in movable_tokens:
            if token.position == 0:
                print(f"{token.id}. "f"Token {token.id} → START")
            else:
                print(f"{token.id}. "f"Token {token.id} → "f"{token.position + die}")

        while True:
            try:
                choice = int(input("Enter token number: "))
            except ValueError:
                print("Please enter a valid token number.")
                continue
            selected_token = None
            for token in movable_tokens:
                if token.id == choice:
                    selected_token = token
                    break
            if selected_token:
                break
            print("Invalid token. Try again.")
        # Move token
        if selected_token.position == 0:
            selected_token.position = 1
            print(f"Token {selected_token.id} "f"entered the board!")
        else:
            selected_token.position += die
            print(f"Token {selected_token.id} "f"moved to "f"{selected_token.position}")
        # Check token finished
        if selected_token.position == self.WIN_POSITION:
            selected_token.finished = True
            print(f"🎯 Token {selected_token.id} "f"finished!")
        print("-" * 30)
        # Check whether all 4 tokens finished
        all_finished = all(
            token.finished
            for token in player.tokens
        )
        if all_finished:
            return True
        return False
    
    def check_capture(self, current_player):
        for player in self.players:

            if player.id == current_player.id:
                continue
            if player.finished:
                continue

            if player.current_position != 0 and player.current_position == current_player.current_position:
                print(f"{current_player.name} captured "f"{player.name}!")

                player.current_position = 0

    def finish_player(self, player):
        player.finished = True

        self.finished_players.append(player)

        position = len(self.finished_players)

        if position == 1:
            print(f"🥇 {player.name} finished 1st!")
        elif position == 2:
            print(f"🥈 {player.name} finished 2nd!")
        elif position == 3:
            print(f"🥉 {player.name} finished 3rd!")


        

    def start(self):

        while True:
            current_player = self.players[self.turn]
            # Skip players who already finished
            if current_player.finished:
                self.next_turn()
                continue

            print(f"\n🎲 {current_player.name}'s turn")

            game = input("Press Enter to play ('stop' to quit): ").lower()

            if game == "stop":
                print("Game Over")
                break

            die = self.roll_dice()

            winner = self.play(current_player, die)

            # Check capture
            # self.check_capture(current_player)

            # Check winner
            if winner:
                self.finish_player(current_player)
                if (len(self.finished_players)== self.PLAYERS_TO_FINISH):
                    self.show_results()
                    break
            # else:
                # self.check_capture(current_player)
            # 6 gives another turn
            if die == 6 and not current_player.finished:
                print(f"{current_player.name} gets another turn!")
            else:
                self.next_turn()

    def show_results(self):
        print("\n🏁 Game Finished!")
        print("\nFinal Results:")
        medals = ["🏆","🥈","🥉"]
        for i, player in enumerate(self.finished_players,start=1):
            medal = (medals[i - 1] if i <= 3 else "")
            print(f"{medal} {i}. "f"{player.name}")
        # Remaining players
        for player in self.players:
            if not player.finished:
                print(f"❌ "f"{len(self.finished_players) + 1}. "f"{player.name} (Lost)")

    def next_turn(self):
        self.turn = (self.turn + 1) % len(self.players)


def main():
    player_count = int(input("Enter player count: "))
    game = LudoGame(player_count)
    game.start()

main()


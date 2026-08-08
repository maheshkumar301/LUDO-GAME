# Ludo Game

A simple Ludo game made using Python.

## Features

* Supports multiple players
* Each player has 4 tokens
* Players take turns
* Dice gives a number from 1 to 6
* A token needs 6 to start
* Rolling 6 gives another turn
* Player can choose which token to move
* Token needs an exact roll to reach position 20
* Finished tokens cannot move again
* Game shows the finishing order
* The last player is shown as the loser

## How to Run

Run the following command:

```bash
python ludo.py
```

Enter the number of players:

```text
Enter player count: 4
```

Then the game starts.

## Basic Rules

All tokens start at home.

```text
Token 0 → HOME
Token 1 → HOME
Token 2 → HOME
Token 3 → HOME
```

A player needs to roll `6` to bring a token onto the board.

After a token starts, it can move according to the dice number.

For example:

```text
Position: 5
Dice: 4
New Position: 9
```

The token must reach exactly position `20`.

If the token is at position `18` and rolls `4`, it cannot move.

## Project Classes

### Token

Handles a player's token and its position.

### Player

Contains the player's information and 4 tokens.

### LudoGame

Handles the game, turns, dice, token movement, and results.


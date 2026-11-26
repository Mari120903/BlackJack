# Blackjack Simulator in Python

A Python project that simulates the game of **Blackjack** with configurable rules, betting strategies, and both **interactive gameplay** and **large-scale simulations**.
The project can be used to explore casino dynamics, evaluate betting strategies, and analyze the probability of **player ruin** over time.

## Overview

This project implements a Blackjack engine capable of running single games, interactive sessions, or long simulations to study the evolution of a player's bankroll.

The simulator models realistic casino mechanics including dealer rules, reshuffling, optional player actions (double down, surrender), and betting strategies such as **fixed bets** and **Martingale**.

The main focus of the project is to explore **probabilistic outcomes and player strategy behavior** through simulation.

## Features

* Complete Blackjack game logic implemented in Python
* Interactive command-line gameplay
* Automated simulations for statistical analysis
* Interactive bankroll and per-hand betting, including affordability checks for double down
* Input validation for deck count, hit limit, bankroll, bet, and betting strategy
* Configurable number of decks (casino shoe)
* Automatic reshuffling when the deck runs low
* Standard casino rules for the dealer
* Optional player actions:

  * **Double Down**
  * **Surrender**
* Support for **soft 17 rule configuration**
* Multiple betting strategies:

  * Fixed betting
  * Martingale strategy
* Simulation of **player ruin** (bankroll reaching zero)
* Tracking of bankroll evolution across many rounds

## Game Mechanics

The simulator follows standard Blackjack rules:

* Number cards keep their value.
* Face cards are worth **10**.
* Aces count as **1 or 11** depending on the optimal hand value.
* Blackjack (Ace + 10-value card) pays **3:2**.
* The dealer draws until reaching **17 or higher**.
* The rule **Stand on Soft 17** can be configured.

Player options may include:

* **Hit** – draw another card
* **Stand** – keep current hand
* **Double Down** – double the bet and receive one final card
* **Surrender** – forfeit the hand and recover half the bet

## Betting Strategies

### Fixed Betting

The player bets a constant amount every round.

### Martingale Strategy

After every loss, the bet doubles in an attempt to recover previous losses.
After a win, the bet resets to the base amount.

This allows experimentation with the **risk and sustainability** of progressive betting systems.

## Simulation Mode

The simulator can run thousands of rounds to observe long-term outcomes.

Metrics that can be analyzed include:

* Bankroll evolution
* Probability of ruin
* Impact of betting strategies
* Effect of different player thresholds (hit limits)

## Interactive Mode

The project also includes a CLI interface that allows a human player to play repeated hands against the simulated dealer while tracking their bankroll. The default starting bankroll is 100 and the default base bet is 10; both can be changed at startup, and the bet can be adjusted before each hand.

The interface displays:

* Player hand
* Dealer visible card
* Player actions (hit, stand, double, surrender)
* Final outcome of each round

## Technologies

* **Python 3**
* Standard library (`random`)
* Optional data analysis and visualization using:

  * `numpy`
  * `matplotlib`

## Project Structure

```
blackjack.py
test_blackjack.py
blackjack (4).py
```

`blackjack.py` is the main executable. `blackjack (4).py` is an alternate standalone version and is not used by the run instructions above.

Main components:

* Deck generation and card handling
* Hand value calculation with soft/hard ace logic
* Dealer behavior
* Game round simulation
* Betting strategy logic
* Bankroll simulation
* Interactive command-line interface

## How to Run

Clone the repository and run the script:

```bash
python blackjack.py
```

You will be prompted to choose between:

1. Interactive gameplay (enter to use the displayed default bankroll and bet)
2. Simulation mode

Example simulation parameters:

* Number of decks
* Player hit limit
* Initial bankroll
* Base bet
* Betting strategy (fixed or martingale)

Run the focused regression tests with:

```bash
python -m unittest -v
```

## Example Use Cases

This project can be used for:

* Learning **probabilistic simulations**
* Studying **casino game dynamics**
* Experimenting with **betting strategies**
* Educational demonstrations of **expected value and risk**

## Possible Extensions

Future improvements could include:

* Implementation of **basic strategy tables**
* Card counting systems
* More advanced betting strategies
* Data export for statistical analysis
* Visualization of simulation results
* Multi-player simulations

## License

This project is open source and intended for educational and experimental purposes.


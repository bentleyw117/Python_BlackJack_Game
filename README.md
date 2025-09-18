# Pygame Blackjack 🃏

This project is a fully functional Blackjack game with a graphical user interface (GUI) built using Python and the Pygame library. It allows you to play the classic casino game against an automated dealer, complete with a betting system.



---
## Features ✨

* **Full Gameplay:** Implements all standard Blackjack rules, including hitting, standing, and betting.
* **Automated Dealer:** The dealer follows standard casino rules, hitting until their hand reaches a score of 17.
* **Betting System:** Start with 500 chips and place bets of 25, 50, or 100. Win big or go bust!
* **Win/Loss Conditions:** The game handles all outcomes, including player bust, dealer bust, Blackjack, and push (tie).
* **Ace Handling:** Correctly calculates the score of an Ace as either 1 or 11, depending on what's most beneficial for the hand.
* **Card Reshuffling:** The deck is automatically reshuffled to ensure fair and random gameplay.

---
## How to Play 🎮

1.  **Place Your Bet:** Click on one of the betting chips (25, 50, or 100) to start a new round.
2.  **Player's Turn:**
    * Press the **H** key to **Hit** (take another card).
    * Press the **S** key to **Stand** (end your turn).
3.  **Dealer's Turn:** Once you stand, the dealer will automatically play out their hand.
4.  **Play Again:** After the round is over, press the **P** key to start a new hand.
5.  **Objective:** Reach 1,000 chips to win the game!

---
## Installation and Setup ⚙️

To run this game on your local machine, you'll need to have Python and Pygame installed.

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    ```
2.  **Install Pygame:**
    ```bash
    pip install pygame
    ```
3.  **Run the script:**
    ```bash
    python your_script_name.py
    ```
> **Note:** Make sure the `blackJackCards` and `fonts` folders are in the same directory as the Python script for the game to load all assets correctly.
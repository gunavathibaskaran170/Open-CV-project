# ============================================================
#  🎮 NUMBER GUESSING GAME — Beginner Python Project
#  Concepts you'll learn:
#    ✅ Variables         ✅ if / elif / else
#    ✅ while loops       ✅ Functions
#    ✅ User input        ✅ Random numbers
#    ✅ String formatting ✅ Simple animation
# ============================================================

import random   # used to pick a secret number
import time     # used for animation delays
import os       # used to clear the screen

# ── COLOURS (called ANSI codes) ──────────────────────────────
# These make text colourful in the terminal!
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
PINK   = "\033[95m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"   # goes back to normal colour


# ── FUNCTION: clear the screen ───────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ── FUNCTION: animated typing effect ─────────────────────────
# Prints one character at a time, like a typewriter
def type_print(text, delay=0.03):
    for letter in text:        # loop through each letter
        print(letter, end="", flush=True)
        time.sleep(delay)
    print()                    # move to next line


# ── FUNCTION: loading bar animation ──────────────────────────
def loading_bar(label="Loading", length=20):
    print(f"\n{CYAN}{label}  [{RESET}", end="", flush=True)
    for i in range(length):
        time.sleep(0.05)
        print(f"{GREEN}█{RESET}", end="", flush=True)
    print(f"{CYAN}]{RESET}\n")


# ── FUNCTION: show a big banner ───────────────────────────────
def banner():
    clear()
    print(CYAN + BOLD)
    print("  ╔══════════════════════════════════════╗")
    print("  ║   🎯  NUMBER  GUESSING  GAME  🎯     ║")
    print("  ╚══════════════════════════════════════╝")
    print(RESET)


# ── FUNCTION: show the result at the end ─────────────────────
def show_result(secret, guesses, name):
    print()
    if guesses <= 3:
        emoji = "🏆"
        rank  = f"{GREEN}AMAZING!{RESET}"
    elif guesses <= 6:
        emoji = "😊"
        rank  = f"{YELLOW}GOOD JOB!{RESET}"
    else:
        emoji = "💪"
        rank  = f"{BLUE}KEEP PRACTISING!{RESET}"

    print(BOLD + "━" * 42 + RESET)
    type_print(f"  {emoji}  {rank}  {emoji}")
    type_print(f"  The secret number was: {GREEN}{secret}{RESET}")
    type_print(f"  You guessed it in {YELLOW}{guesses} tries{RESET}, {name}!")
    print(BOLD + "━" * 42 + RESET)


# ── FUNCTION: one full round of the game ─────────────────────
def play_game(name, low, high):
    # Pick a random secret number between low and high
    secret = random.randint(low, high)

    guesses   = 0      # how many times the player has guessed
    max_tries = 7      # maximum allowed guesses

    type_print(f"\n  I picked a number between {CYAN}{low}{RESET} and {CYAN}{high}{RESET}.")
    type_print(f"  You have {YELLOW}{max_tries} tries{RESET}. Good luck!\n")

    # ── MAIN GAME LOOP ────────────────────────────────────────
    while guesses < max_tries:

        tries_left = max_tries - guesses
        print(f"  {PINK}Tries left: {tries_left}{RESET}")

        # Ask the player for a guess
        try:
            guess = int(input(f"  {BOLD}Your guess ➜  {RESET}"))
        except ValueError:
            # If they type something that isn't a number
            print(f"  {RED}⚠  Please type a NUMBER!{RESET}\n")
            continue    # go back to the top of the loop

        guesses += 1    # add 1 to the guess counter

        # ── CHECK THE GUESS ───────────────────────────────────
        if guess == secret:
            # Correct!
            print(f"\n  {GREEN}🎉 YES! {guess} is correct!{RESET}")
            show_result(secret, guesses, name)
            return guesses          # exit the function

        elif guess < secret:
            # Too low
            diff = secret - guess
            if diff <= 5:
                hint = f"{YELLOW}↑  Very close! Go a tiny bit higher.{RESET}"
            elif diff <= 15:
                hint = f"{YELLOW}↑  Higher!{RESET}"
            else:
                hint = f"{RED}↑  Much higher!{RESET}"
            print(f"  {hint}\n")

        else:
            # Too high
            diff = guess - secret
            if diff <= 5:
                hint = f"{YELLOW}↓  Very close! Go a tiny bit lower.{RESET}"
            elif diff <= 15:
                hint = f"{YELLOW}↓  Lower!{RESET}"
            else:
                hint = f"{RED}↓  Much lower!{RESET}"
            print(f"  {hint}\n")

    # ── OUT OF TRIES ──────────────────────────────────────────
    print(f"\n  {RED}😢 Out of tries! The number was {BOLD}{secret}{RESET}{RED}.{RESET}")
    print(f"  Better luck next time, {name}!\n")
    return guesses


# ── FUNCTION: choose difficulty ───────────────────────────────
def choose_difficulty():
    print(f"\n  {BOLD}Choose difficulty:{RESET}")
    print(f"  {GREEN}1{RESET} → Easy    (1 – 20)")
    print(f"  {YELLOW}2{RESET} → Medium  (1 – 50)")
    print(f"  {RED}3{RESET} → Hard    (1 – 100)")

    while True:
        choice = input(f"\n  {BOLD}Enter 1, 2 or 3 ➜  {RESET}")
        if choice == "1":
            return 1, 20
        elif choice == "2":
            return 1, 50
        elif choice == "3":
            return 1, 100
        else:
            print(f"  {RED}Please enter 1, 2 or 3.{RESET}")


# ── MAIN PROGRAM ─────────────────────────────────────────────
def main():
    banner()
    loading_bar("Starting game", length=25)
    banner()

    # Welcome message
    type_print(f"  {CYAN}Welcome to the Number Guessing Game!{RESET}", delay=0.04)
    type_print(f"  I'll think of a number. You guess it.", delay=0.03)

    # Ask the player's name
    name = input(f"\n  {BOLD}What's your name? ➜  {RESET}").strip()
    if name == "":
        name = "Player"    # default name if they press Enter

    print(f"\n  {GREEN}Hello, {BOLD}{name}{RESET}{GREEN}! Let's play! 🎮{RESET}")

    # ── GAME LOOP (play multiple rounds) ─────────────────────
    total_score = 0
    rounds      = 0

    while True:
        low, high = choose_difficulty()
        guesses   = play_game(name, low, high)

        # Score = fewer guesses = more points
        points      = max(0, 100 - guesses * 10)
        total_score += points
        rounds      += 1

        print(f"\n  {CYAN}Points this round: {YELLOW}{points}{RESET}")
        print(f"  {CYAN}Total score:       {YELLOW}{total_score}{RESET}")

        # Ask to play again
        again = input(f"\n  {BOLD}Play again? (y / n) ➜  {RESET}").lower()
        if again != "y":
            break
        banner()

    # ── GOODBYE ───────────────────────────────────────────────
    print()
    loading_bar("Saving score", length=20)
    type_print(f"  {GREEN}Thanks for playing, {BOLD}{name}{RESET}{GREEN}!{RESET}", 0.04)
    type_print(f"  {YELLOW}🏅 Final score: {BOLD}{total_score}{RESET}{YELLOW}  ({rounds} round(s)){RESET}", 0.04)
    type_print(f"  {CYAN}See you next time! 👋{RESET}\n", 0.04)



if __name__ == "__main__":
    main()
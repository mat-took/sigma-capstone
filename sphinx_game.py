"""
Artefact of the Sphinx, by Matheus Soffiati
Please don't change anything from sections flagged with (!).
"""

import time
import sys
import os
import random
import questionary
from rich.console import Console
from questionary import Style
from rotating_dice import rotate
from design import screen_width, text_colour, colour1, colour2, riddle_dict, title_screen, lose_text


# (!) Initialise permanent variables

artifact = None

difficulty = None

player_name = None

console = Console(width=screen_width, style=text_colour)

qty_style = Style(
    [("qmark", " "), ("instruction", " "), ("text", "fg:#008787")])

artifact_dict = {'Easy': 'd4', 'Medium': 'd6', 'Hard': 'd8'}

# (!) Functions


def refresh_page(headline):
    console.clear()
    console.rule(f"[magenta]:lion_face: {headline} :eagle:[/]",)


def welcome_message():
    refresh_page('Menu')
    console.print(
        f"\n[{colour1}]Welcome to Artifact of the Sphinx![/{colour1}]\n")
    console.print("You are part of the crown's first expedition team, sent to find a mysterious artifact hidden somewhere in the Great Sphinx. It is said that the artifact can grant immense power to those who can decipher it's runes. However, the runes are protected by a series of riddles that must be solved in order to unlock their secrets. Do you have what it takes to decipher the runes and claim the power of the Sphinx?\n")
    console.print(f"[{colour2}]Let the adventure begin![/{colour2}]\n")


def ask_name():
    global player_name

    player_name = input('Enter your name:')

    if player_name == '':
        while player_name == '':
            console.print(
                '[bold red] I asked for a name, not silence.[/bold red]')
            player_name = input('Enter your name:')

    player_name = player_name.lower()

    player_name = player_name[0].upper()+player_name[1:]


def choose_difficulty():
    global difficulty, artifact, artifact_dict

    difficulty = questionary.select("Select a difficulty:", choices=[
        'Easy', 'Medium', 'Hard'], style=qty_style).ask()

    artifact = artifact_dict[difficulty]


def choose_riddle():

    global riddle_dict, difficulty

    # number of sides on shape
    riddle_id = random.choice([number for number in riddle_dict])

    riddle_question = riddle_dict[riddle_id]['riddle']

    riddle_answers = riddle_dict[riddle_id]['answer']

    riddle_dict.pop(riddle_id)

    return riddle_question, riddle_answers


def ask_riddles():

    # number of sides on shape
    number_of_riddles = int(artifact_dict[difficulty][1:])

    guesses = 0

    riddles_solved = 0

    # Riddle Loop
    while riddles_solved < number_of_riddles:

        # Checks condition of previous guess loop- ignore if first riddle
        if guesses == 3:
            lose_game()

        else:

            guesses = 0  # reset

            question, answers = choose_riddle()

            rotate(artifact, question, duration=7)

        # Guess Loop
        while guesses < 3:

            refresh_page(f"Guess {str(guesses)}")

            console.print()

            console.print(f"[bold red]{question}[/bold red]")

            user_answer = input('\n Enter your answer:').lower()

            if user_answer in answers:

                riddles_solved += 1

                rotate(artifact, 'Correct.', duration=3)

                break

            else:
                guesses += 1


def lose_game():
    refresh_page('Guess 3')
    console.print(f"{lose_text}", justify="center")
    replay_game()
    quit


def win_game():
    rotate(
        artifact, f"...Magnificent! Go forth {player_name}, and use my power to bring ruin to your enemies!", duration=10)
    refresh_page("You win!")
    console.print(
        "\n You took the artifact home and the Queen is delighted! It heats up to fifty degrees celsius: perfect for keeping your hands toasty in winter.\n")
    replay_game()
    return


def replay_game():
    replay = questionary.select("", choices=[
        'Play Again', 'Quit'], style=qty_style).ask()
    if replay == 'Play Again':
        main()
    elif replay == 'Quit':
        quit


def start_screen():
    console.print(f"{title_screen}")
    time.sleep(4)

    # clear screen
    if sys.platform == 'win32':
        os.system('cls')
    else:
        os.system('clear')


def dialogue(text):
    console.print(text)
    input('')


# (!) main


def main():
    welcome_message()

    choose_difficulty()

    # Part 1, can encase in a function

    refresh_page('Press Enter to continue...')

    input('')

    refresh_page('Artifact of the Sphinx')

    dialogue(
        '\nAfter days of dodging traps and mapping corridors to nowhere, you reach the innermost chamber of the sphinx, alone.')

    dialogue(
        'The chamber is tall and etched with hieroglyphs; in each of the four corners of the room stands a pristine limestone pillar.')

    dialogue(
        'Everything seems eerily untouched by the centuries of neglect, with the only sign of age being the thick, ancient dust suffocating the room.')

    dialogue(
        'You take a deep, dry inhale, and feel the very walls of the room contract and expand with the movement of your chest.')

    rotate(artifact, 'Come to me.', duration=5)

    refresh_page('Artifact of the Sphinx')

    dialogue('\nYou are beckoned by the lull of a soft voice.')

    dialogue('[bold red]Come to me.[/bold red]')

    dialogue('Drawn across the chamber, you reach the base of a plinth. Atop it lays a small object, spinning with an alabaster glow that was previously concealed by the dust. The voice calls to you from it.')

    dialogue(
        '[bold red]What is your name?[/bold red]')

    dialogue('The voice speaks slowly, sounding out every syllable as if learning speech for the first time; the glow of its edges inflect with its hissing voice.')

    ask_name()

    dialogue(f"[bold red]{player_name}? Ah I see now...[/bold red]")

    dialogue("[bold red]I am the artifact, treasure of treasures. To tap into my well of power, you must first pass a test of knowledge.[/bold red]")

    # Part 2

    refresh_page('Artifact of the Sphinx')

    dialogue(
        f"\n[bold red]Inscribed on my body there are questions, [/bold red]{artifact_dict[difficulty][1:]}[bold red] in total. You will answer one at a time, and upon doing so correctly, you release a fraction of my power. Answer a question incorrectly more than [/bold red]{3}[bold red] times, and [/bold red][red]flames[/red][bold red] shall be your reward.[/bold red]\n\n[white]Press Enter to continue...[/white]")

    ask_riddles()

    win_game()


if __name__ == "__main__":
    start_screen()
    main()

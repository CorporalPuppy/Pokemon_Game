# current issues:
# finds another opponent if the chosen character is dead
# the death of opponents are not registered over the next match
# opponent that are dead will die once the fight starts

# LIBRARIES
import time
import random

# List of Playable Character Information.
characters = [{"Name": "Miguel Diaz",
               "Health": 110,
               "Attacks": {"Jab": 5,
                           "Low Kick": 10,
                           "High Kick": 20,
                           "Absoulte Attack": 50,
                           "Rage Attack": 60}
               },
              {"Name": "Robby Keane",
               "Health": 150,
               "Attacks": {"Jab": 5,
                           "Punch": 10,
                           "Counter": 20,
                           "Drum Tech": 30,
                           "Total Concentration": 60,
                           "Absoulte Defense": 60}
               },
              {"Name": "Kwon",
               "Health": 90,
               "Attacks": {"Straight Punch": 5,
                           "Punch": 10,
                           "Counter": 20,
                           "High Kick": 30,
                           "Quick Flash": 50,
                           "Absoulte Speed": 60}
               },
              {"Name": "Axel",
               "Health": 180,
               "Attacks": {"Triple Combo": 10,
                           "Absoulte Counter": 30,
                           "Absoulte Attack": 50,
                           "Absoulte Defense": 50,
                           "Absoulte Speed": 60}
               },
              ]

# List of Enemy Character Information.
opponents = [{"Name": "Tory Nickels",
              "Health": 75,
              "Attacks": {"Rounded Assault": 30,
                          "Total Counter": 40,
                          "Absoulte Attack": 50}
              },
             {"Name": "Hawk",
              "Health": 85,
              "Attacks": {"Direct Kick": 20,
                          "Dominance": 40,
                          "Absoulte Attack": 50}
              },
             {"Name": "Eli Motswicks",
              "Health": 100,
              "Attacks": {"Passive Defense": 30,
                          "Passive Attack": 30,
                          "Absoulte Counter": 40}
              }
             ]

total_eliminations = []  # Stores the information of eliminated enemy.
dead_allies = []  # Stores the information of deceased allies.


# FUNCTIONS
def generate_random_num(max_num):
    # This function generates a random number using the random library.
    # Parameters include max_num which will specify the maximum randomly generated number.
    # Returns the randomly generated number .
    num = random.randint(1, max_num)
    return num


def random_countdown(max_num):
    # This function randomly generates a number and uses it to create a waiting screen using a '.' character.
    # Parameters include max_num which will specify the maximum randomly generated number.
    # This function does not return a value.
    countdown = random.randint(2, max_num)
    for i in range(countdown):
        print('.', end=" ")
        time.sleep(1)
    print('.')


def get_valid_int_input(max_num):
    # This function reuses the user input error detection codes into a while loop.
    # Parameters include max_num which will specify the maximum allowed number answer. max_num is number inclusive.
    # The function returns a valid user inputted number.
    while True:
        try:
            choice = int(input("Answer: "))
            # checks if inputted numeber
            if max_num < choice < 0:
                print(f"Please enter a number from 1 to {max}.")
            elif max_num >= choice > 0:
                return choice
            else:
                print(f"Please enter a number from 1 to {max}.")
        except ValueError:
            print("Please enter a number")


# Display all the available character's name
def display_characters():
    print('*' * 50)
    print("Pick a character")

    for i in range(len(characters)):
        print(f"{i + 1}. {(characters[i]['Name'])} : {(characters[i]['Health'])} Health Left")

    current_character = get_valid_int_input(len(characters))
    print(f"You have chosen {characters[current_character - 1]['Name']}")
    return characters[current_character - 1]


def find_opponents():
    print('*' * 50)
    current_opponent = opponents[(generate_random_num(len(opponents))) - 1]
    print(f"You have encountered a crazy {current_opponent['Name']}")
    return current_opponent


def battle(character, opponent):
    while True:
        # check if opponent is still alive
        if opponent['Health'] <= 0:
            return character

        # Opponent Attacks
        print('*' * 50)
        opponent_attack_name = get_random_opponent_attack(opponent)

        # Opponent Attack Maths
        print(
            f"{opponent['Name']} used {opponent_attack_name} dealing {opponent['Attacks'][opponent_attack_name]} damage")
        character['Health'] = character['Health'] - opponent['Attacks'][opponent_attack_name]
        print(f"You only have {character['Health']} health left after {opponent['Name']} used {opponent_attack_name}")
        random_countdown(7)

        # checks if player is still alive
        if character['Health'] <= 0:
            return opponent

        # Player Attacks
        print('*' * 50)
        print("Pick your attack")
        for attack_no, attack_name in enumerate(character['Attacks'].keys()):
            print(f"{attack_no + 1}. {attack_name}")

        choice = get_valid_int_input(len(character['Attacks']))

        character_attack_list = []
        for attack in character['Attacks'].keys():
            character_attack_list.append(attack)

        attack_name = character_attack_list[choice - 1]

        # Player Attacks Maths
        print('*' * 50)
        print(f"You used {attack_name} on {opponent['Name']} dealing {character['Attacks'][attack_name]} damage")
        opponent['Health'] = opponent['Health'] - character['Attacks'][attack_name]
        print(f"{opponent['Name']} only has {opponent['Health']} health after you used {attack_name}")
        random_countdown(7)


def get_random_opponent_attack(opponent):
    attack_index = generate_random_num(len(opponent['Attacks']) - 1)

    opponent_attack_list = []
    for attack in opponent['Attacks'].keys():
        opponent_attack_list.append(attack)

    opponent_attack_name = opponent_attack_list[attack_index]

    return opponent_attack_name


# MAIN
while True:
    # find opponents
    current_opponent = find_opponents()  # note: returns the index number of the opponent in the dictionary
    print("What would you do?")
    print("1. Fight")
    print("2. Run")
    run_or_fight_choice = get_valid_int_input(2)

    if run_or_fight_choice == 1:
        print(f"You have chosen to fight {current_opponent['Name']}")
        current_character = display_characters()

        # checks if the chosen character is dead or alive
        if current_character['Health'] > 0:
            victor = battle(current_character, current_opponent)

            # deals with the battle aftermath
            if victor == current_character:
                print("You have emerged victorious!!")
                total_eliminations.append(current_opponent)
            elif victor == current_opponent:
                dead_allies.append(current_character)
                print(f"Your character {current_character['Name']} is eliminated")

        else:
            print("Please pick a ally that is alive (Hint: Health must be more than 0)")

        # if all players are dead
        if len(characters) == len(dead_allies):
            print("GAME OVER - You Died")
            print('*' * 50)
            print("PERSONAL HALL OF FAME")
            print(f"Eliminations: {len(total_eliminations)}")

    random_countdown(7)

"""
CURRENT ISSUES:
1. finds another opponent if the chosen character is dead - ALMOST
2. the death of opponents are not registered over the next match
3. opponent that are dead will die once the fight starts

POSSIBLE ADDITIONS:
1. Add unique death messages to each character
2. Unique attacks that negates the next attack by the opponent
3. add accuracy stat
4. make the first move user random
"""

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
    """
    This function generates a random number using the random library.
    Parameters include max_num which will specify the maximum randomly generated number.
    Returns the randomly generated number .
    """
    num = random.randint(1, max_num)
    return num


def random_countdown(max_num):
    """
    This function randomly generates a number and uses it to create a waiting screen using a '.' character.
    Parameters include max_num which will specify the maximum randomly generated number.
    This function does not return a value.
    """
    countdown = random.randint(2, max_num)
    for i in range(countdown):
        print('.', end=" ")
        time.sleep(1)
    print('.')


def get_valid_int_input(max_num):
    """
    This function reuses the user input error detection codes into a while loop.
    Parameters include max_num which will specify the maximum allowed number answer. max_num is number inclusive.
    The function returns a valid user inputted number.
    """
    while True:
        try:
            choice = int(input("Answer: "))
            # checks if inputted number is within the range of expected numbers
            if max_num < choice < 0:
                print(f"Please enter a number from 1 to {max}.")
            elif max_num >= choice > 0:
                return choice
            else:
                print(f"Please enter a number from 1 to {max}.")

        except ValueError:
            print("Please enter a number")


def display_characters():
    """
    This function displays playable character to the user alongside the feature to chose which character
    This function does not require or have a parameter
    The function returns the character that has been chosen for use by the user
    """
    print('*' * 50)
    print("Pick a character")

    for i in range(len(characters)):
        print(f"{i + 1}. {(characters[i]['Name'])} : {(characters[i]['Health'])} Health Left")

    current_character = get_valid_int_input(len(characters))  # sets current character to the chosen character
    print(f"You have chosen {characters[current_character - 1]['Name']}")
    return characters[current_character - 1]


def find_opponents():
    """
    This function will get a random opponent as the current enemy and stores it inside a variable
    This function does not require a parameter to operate
    The function returns the randomly chosen opponent as the enemy against the user.
    """
    print('*' * 50)
    current_opponent = opponents[(generate_random_num(len(opponents))) - 1]
    print(f"You have encountered a crazy {current_opponent['Name']}")
    return current_opponent


def battle(character, opponent):
    """
    This function runs the entire battle sequence math that is required for the program to run smoothly
    :param character: Character will hold the current user playable character that will match against the enemy
    :param opponent: Opponent will hold the current enemy of the user that will fight the user
    :return: This function returns whoever the VICTOR of the battle.
    """
    while True:
        if opponent['Health'] <= 0:  # checks if the opponent health is 0. This would mean the user is the VICTOR
            return character

        print('*' * 50)
        opponent_attack_name = get_random_opponent_attack(opponent)

        # The following lines will display and calculate the opponents attack that is dealt onto the user.
        # This will also display the battle sequence that is happening
        print(
            f"{opponent['Name']} used {opponent_attack_name} dealing {opponent['Attacks'][opponent_attack_name]} damage")
        character['Health'] = character['Health'] - opponent['Attacks'][opponent_attack_name]
        print(f"You only have {character['Health']} health left after {opponent['Name']} used {opponent_attack_name}")
        random_countdown(7)  # Pauses the entire game for user to digest the previous info

        if character['Health'] <= 0:  # checks if the user's health is 0. This would mean the opponent is the VICTOR
            return opponent

        # The following lines will display the user's playable character's move-set.
        # This following will also store the user's move-set choice against the enemy.
        print('*' * 50)
        print("Pick your attack")
        for attack_no, attack_name in enumerate(character['Attacks'].keys()):
            print(f"{attack_no + 1}. {attack_name}")

        choice = get_valid_int_input(len(character['Attacks']))

        character_attack_list = []
        for attack in character['Attacks'].keys():
            character_attack_list.append(attack)

        attack_name = character_attack_list[choice - 1]

        # The following lines will display and calculate the user's attack that is dealt onto the opponent.
        # This will also display the battle sequence that is happening throughout the battle
        print('*' * 50)
        print(f"You used {attack_name} on {opponent['Name']} dealing {character['Attacks'][attack_name]} damage")
        opponent['Health'] = opponent['Health'] - character['Attacks'][attack_name]
        print(f"{opponent['Name']} only has {opponent['Health']} health after you used {attack_name}")
        random_countdown(7) # Pauses the entire game for user to digest the previous info


def get_random_opponent_attack(opponent):
    """
    This function's purpose is to acquire a random attack from the current opponent's move_set stored in the dictionary.
    :param opponent: This will store the opponent that will be subject to chose from of random attacks.
    :return: This function will return the key value of the opponent's attack-set
    """
    attack_index = generate_random_num(len(opponent['Attacks']) - 1)

    opponent_attack_list = []
    for attack in opponent['Attacks'].keys():
        opponent_attack_list.append(attack)

    opponent_attack_name = opponent_attack_list[attack_index]

    return opponent_attack_name


def get_2d_index_value(target, base):
    """
    This function is designed to find the index number of the target list inside the base list.
    Target Parameter will store the list we want to find the index number of from the base list.
    Base Parameter will be the list is the function is trying to locate the target within.
    This will return the index number of the target list.
    """
    found_suspect = False
    for suspect in range(len(base)):
        if base[suspect]['Name'] == target['Name']:
            found_suspect = True
            return suspect
    if found_suspect == False:
        return f"Cannot Find {target['Name']} in the base list"


# MAIN
while True:
    current_opponent = find_opponents()  # Calls the function that will display all the playable characters.
    print("What would you do?")
    print("1. Fight")
    print("2. Run")
    run_or_fight_choice = get_valid_int_input(2)

    # The following code will manage the battle sequences.
    # This will also manage what will happen after each battle depeing on the VICTOR.
    if run_or_fight_choice == 1:
        print(f"You have chosen to fight {current_opponent['Name']}")
        current_character = display_characters()

        # Checks if the chosen character is dead or alive
        # If user is still alive then we will initiate the battle
        if current_character['Health'] > 0:
            victor = battle(current_character, current_opponent)

            # These will deal with what will happen after either player or enemy is eliminated.
            # If the user emerges victorious then we will append the opponent to the hall of fame.
            # Else if the user dies to the enemy then we will append the current character to one of the dead allies
            if victor == current_character:
                print("You have emerged victorious!!")

                # The following code will append the current enemy to the dead enemies.
                # The following will also remove the current enemy from the opponents list.
                # This will avoid the program from using the same opponent again later.
                total_eliminations.append(current_opponent)

                current_opponent_index = get_2d_index_value(current_opponent, opponents)
                opponents.pop(opponents[current_opponent_index])

            elif victor == current_opponent:
                print(f"Your character {current_character['Name']} is eliminated")

                # The following code will append the current character to the dead enemies.
                # The following will also remove the current character from the character list.
                # This will avoid the user from picking a dead character.
                dead_allies.append(current_character)

                current_character_index = get_2d_index_value(current_character, characters)
                characters.pop(characters[current_character_index])

        else:  # This will run if chosen character by the user is not alive rather it WAS killed.
            print("Please pick a ally that is alive (Hint: Health must be more than 0)")

        # This will run the overall Game Over sequences
        # This condition will be achieved if all the characters of the user is dead.
        if len(characters) == len(dead_allies):
            print("GAME OVER - You Died")
            print('*' * 50)
            print("PERSONAL HALL OF FAME")
            print(f"Eliminations: {len(total_eliminations)}")

    random_countdown(7)  # A short pause before another match will begin

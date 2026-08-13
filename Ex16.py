import random


def password_generator():

    letter_dictionary = {
        1: "a", 2: "b",  3: "c", 4: "d",
        5: "e", 6: "f", 7: "g", 8: "h",
        9: "i", 10: "j", 11: "k", 12: "l",
        13: "m", 14: "n", 15: "o", 16: "p",
        17: "q", 18: "r", 19: "s", 20: "t",
        21: "u", 22: "v", 23: "w", 24: "x",
        25: "y", 26: "z",
    }
    special_char_dictionary = {
        1: "!", 2: "@", 3: "#", 4: "$",
        5: "%", 6: "^", 7: "&", 8: "*",
        9: "_", 10: "?"
    }
    word_dictionary = {
        1: "Honey", 2: "Gamer", 3: "Bob", 4: "Cicada",
        5: "Matt", 6: "King", 7: "Balloon", 8: "Admin"
    }

    print("Randomly generate a password of the following security level:\nLow\nMedium\nHigh")
    pass_diff_list = ["low", "medium", "high"]
    all_input_filled = False
    level_input_filled = False
    length_input_filled = False

    while not level_input_filled:
        password_level = input("Enter Difficulty: ")
        if password_level.lower() in pass_diff_list:
            level_input_filled = True
        else:
            print("Invalid Difficulty")

    while not length_input_filled:
        try:
            password_length = int(input("Password Length: "))
            if 7 < password_length < 51:
                length_input_filled = True
            else:
                print("Password length must be between 8 and 50 characters")
        except ValueError:
            print("Enter a number")

    password_components = ["letter", "number","special"]


    password_char_list = []
    if password_level.lower() == "high":
        for i in range(password_length):
            next_char = password_components[random.randint(0, 2)]
            if next_char == "number":
                password_char_list.append(f"{random.randint(1, 9)}")
            if next_char == "letter":
                letter = letter_dictionary.get(random.randint(1, 26))
                letter_case = random.randint(0, 1)
                if letter_case == 0:
                    password_char_list.append(letter.lower())
                else:
                    password_char_list.append(letter.upper())
            if next_char == "special":
                password_char_list.append(special_char_dictionary.get(random.randint(1, 10)))
    elif password_level.lower() == "medium":
        for i in range(password_length):
            next_char = password_components[random.randint(0, 1)]
            if next_char == "number":
                password_char_list.append(f"{random.randint(1, 9)}")
            if next_char == "letter":
                letter = letter_dictionary.get(random.randint(1, 26))
                letter_case = random.randint(0, 1)
                if letter_case == 0:
                    password_char_list.append(letter.lower())
                else:
                    password_char_list.append(letter.upper())
    elif password_level.lower() == "low":
        word = word_dictionary.get(random.randint(1, 8))
        password_char_list.append(word)
        for i in range(password_length-len(word)):
            password_char_list.append(f"{random.randint(1, 9)}")

    password = "".join(password_char_list)
    return password


print(password_generator())

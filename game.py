import random


def get_the_start_number_of_pencils():
    print("How many pencils would you like to use:")
    while True:
        how_many_pencils_start = input()
        is_it_numeric = how_many_pencils_start.isdigit()
        if is_it_numeric:
            if int(how_many_pencils_start) > 0:
                how_many_pencils_start = int(how_many_pencils_start)
                return how_many_pencils_start
            elif int(how_many_pencils_start) == 0:
                print("The number of pencils should be positive")
            elif int(how_many_pencils_start) < 0:
                print("The number of pencils should be numeric")
        elif not is_it_numeric:
            print("The number of pencils should be numeric")


def pick_first_player(player_one, player_two):
    print(f"Who will be the first ({player_one}, {player_two})")

    while True:
        first_player = input()
        if first_player != player_one and first_player != player_two:
            print(f"Choose between {player_one} and {player_two}")
        elif first_player == player_one:
            return player_one
        elif first_player == player_two:
            return player_two


def draw_pencils(no_of_pencils):
    print(no_of_pencils * "|")


def whose_turn(player_name):
    print(f"{player_name}'s turn:")


def bot_no_of_pencils(player_one, no_of_pencils):
    while True:
        if no_of_pencils % 4 == 0:
            print(3)
            no_of_pencils -= 3
            print(no_of_pencils * "|")
            return no_of_pencils
        elif no_of_pencils in range(3, 10000, 4):
            print(2)
            no_of_pencils -= 2
            print(no_of_pencils * "|")
            return no_of_pencils
        elif no_of_pencils in range(5, 10000, 4):
            result = random.randint(1, 3)
            print(result)
            no_of_pencils -= result
            print(no_of_pencils * "|")
            return no_of_pencils
        elif no_of_pencils % 2 == 0 and no_of_pencils % 4 != 0:
            print(1)
            no_of_pencils -= 1
            print(no_of_pencils * "|")
            return no_of_pencils
        elif no_of_pencils == 1:
            print(1)
            no_of_pencils -= 1
            print(f"{player_one} won!")
            return no_of_pencils


def not_bot_no_of_pencils(player_bot, no_of_pencils):
    while True:
        no_pencils = input()

        if no_pencils not in ['1', '2', '3', 1, 2, 3]:
            print("Possible values: '1', '2', '3'")
        elif 0 < int(no_pencils) <= 3 and no_of_pencils > 1:
            no_pencils = int(no_pencils)
            no_of_pencils -= no_pencils
            print(no_of_pencils * "|")
            return no_of_pencils
        elif int(no_pencils) == no_of_pencils:
            no_pencils = int(no_pencils)
            print(f"{player_bot} won!")
            no_of_pencils -= no_pencils
            return no_of_pencils
        elif int(no_pencils) > no_of_pencils:
            print("Too many pencils were taken")


def start_the_game(player, player_one, player_bot, start_pencils_no):
    pencils_left = start_pencils_no
    while pencils_left > 0:
        if player == player_one:
            whose_turn(player_one)
            pencils_left = not_bot_no_of_pencils(player_bot, start_pencils_no)
            player = player_bot
            start_pencils_no = pencils_left
            if start_pencils_no == 0:
                break
        elif player == player_bot:
            whose_turn(player_bot)
            pencils_left = bot_no_of_pencils(player_one, start_pencils_no)
            player = player_one
            start_pencils_no = pencils_left
            if start_pencils_no == 0:
                break


def main():
    no_of_pencils = get_the_start_number_of_pencils()
    player_one = "Ed"
    player_bot = "Bob"
    player = pick_first_player(player_one=player_one, player_two=player_bot)
    draw_pencils(no_of_pencils=no_of_pencils)
    start_the_game(player, player_one, player_bot, no_of_pencils)


if __name__ == "__main__":
    main()

import pickle

FILENAME = "dungeon_save.dat"

def save_game(player_info):
    with open(FILENAME, "wb") as file:
        pickle.dump(player_info, file)

def main_menu(player_info, player_inventory):
    while True:
        print("=====DUNGEON EXPLORER=====")
        print("1. New Game")
        print("2. Load Game")
        print("3. Exit")
        command = input("Enter your choice: ")

        if command == "1":
            new_game(player_info, player_inventory)
            break
        elif command == "2":
            load_game(player_info, player_inventory)
            break
        elif command == "3":
            break
        else:
            print("Invalid command.")

def new_game(player_info, player_inventory):
    print("===== DUNGEON EXPLORER =====")
    print()
    name = input("Please enter your name: ")
    player_info = [name, 100, 0, 0]
    rooms = 0
    save_game(player_info)

    print()
    print(f"Welcome to the dungeon, {name}!")
    print()
    game_choice(player_info, player_inventory)

def load_game(player_info, player_inventory):
    with open(FILENAME, "rb") as file:
        player_info = pickle.load(file)
    print()
    print(f"Welcome back, {player_info[0]}!")
    print()
    game_choice(player_info, player_inventory)
    
def status(player_info, player_inventory):
    print("===== DUNGEON EXPLORER =====")
    print(f"Player: {player_info[0]}")
    print(f"Health: {player_info[1]}")
    print(f"Gold: {player_info[2]}")
    print(f"Rooms Explored: {player_info[3]}/10")
    print()
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")
    print()

def game_choice(player_info, player_inventory):
    status(player_info, player_inventory)

def main():
    player_info = []
    player_inventory = []
    
    main_menu(player_info, player_inventory)
        

if __name__ == "__main__":
    main()

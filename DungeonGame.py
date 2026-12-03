import pickle, random, monsters

FILENAME = "dungeon_save.dat"

def save_game(player_info, rooms_explored, player_inventory):
    dungeon_save = [player_info, rooms_explored, player_inventory]
    with open(FILENAME, "wb") as file:
        pickle.dump(dungeon_save, file)
    print()
    print("Your game has been saved!")
    print()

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
            print()
            print("Farewell!")
            print()
            break
        else:
            print("Invalid command.")

def new_game(player_info, player_inventory):
    print("===== DUNGEON EXPLORER =====")
    print()
    name = input("Please enter your name: ")
    player_info = [name, 100, 0]
    player_inventory = []
    rooms_explored = [0]
    save_game(player_info, rooms_explored, player_inventory)

    print()
    print(f"Welcome to the dungeon, {name}!")
    print()
    game_choice(player_info, player_inventory, rooms_explored)

def load_game(player_info, player_inventory):
    with open(FILENAME, "rb") as file:
        dungeon_save = pickle.load(file)
        player_info = dungeon_save[0]
        player_inventory = dungeon_save[2]
        rooms_explored = dungeon_save[1]
    print()
    print(f"Welcome back, {player_info[0]}!")
    print()
    game_choice(player_info, player_inventory, rooms_explored)
    
def status(player_info, player_inventory, rooms_explored):
    print("===== DUNGEON EXPLORER =====")
    print(f"Player: {player_info[0]}")
    print(f"Health: {player_info[1]}")
    print(f"Gold: {player_info[2]}")
    print(f"Rooms Explored: {rooms_explored[0]}/10")
    print()
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")
    print()

def game_choice(player_info, player_inventory, rooms_explored):
    rooms = rooms_explored[0]
    if rooms == 10:
        win(player_info, player_inventory, rooms_explored)
        
    else:
        status(player_info, player_inventory, rooms_explored)
        while True:
            command = input("Enter your choice: ")
            if command == "1":
                explore(player_info, player_inventory, rooms_explored)
                break
            elif command == "2":
                inventory(player_inventory)
            elif command == "3":
                heal(player_info, player_inventory)
            elif command == "4":
                save_game(player_info, rooms_explored, player_inventory)
            elif command == "5":
                print()
                print("Farewell!")
                break
            else:
                print("Invalid Command. Please try again.")

def explore(player_info, player_inventory, rooms_explored):
    while True:   
        room = random.randint(1,10)
        if room == 1 or room == 2 or room == 3 or room == 4:
            rooms_explored[0] += 1
            monster_info = monsters.monster()
            monsters.combat(player_info, player_inventory, rooms_explored, monster_info)
            break
        elif room == 6 or room == 7 or room == 5:
            rooms_explored[0] += 1
            treasure(player_info, player_inventory, rooms_explored)
            break
        elif room == 8 or room == 9:
            rooms_explored[0] += 1
            potion(player_info, player_inventory, rooms_explored)
            break
        elif room == 10:
            rooms_explored[0] += 1
            empty_room(player_info, player_inventory, rooms_explored)
            break
        
def inventory(player_inventory):
    print("===== INVENTORY =====")
    if len(player_inventory) == 0:
        print()
        print("Your inventory is empty.")
        print()
    else:
        print()
        for i, item in enumerate(player_inventory, 1):
            print(f"{i}. {item}")
        print(f"Total Items: {len(player_inventory)}")
        print()
    
def treasure(player_info, player_inventory, rooms_explored):
    player_gold = player_info[2]
    treasure = random.randint(10,30)
    player_info[2] = player_gold + treasure
    print()
    print("===== DUNGEON EXPLORER =====")
    print()
    print("You discovered a treasure chest!")
    print(f"You found {treasure} gold!")
    print(f"Total Gold: {player_info[2]}")
    print()
    game_choice(player_info, player_inventory, rooms_explored)

def potion(player_info, player_inventory, rooms_explored):
    player_inventory.append("Healing Potion")
    print()
    print("===== DUNGEON EXPLORER =====")
    print()
    print("You found a healing potion!")
    print()
    game_choice(player_info, player_inventory, rooms_explored)

def heal(player_info, player_inventory):
    player_health = player_info[1]
    if len(player_inventory) == 0:
        print()
        print(f"You don't have any healing potions!")
        print()
    else:
        player_inventory.pop(len(player_inventory)-1)
        player_health = player_health + 25
        if player_health > 100:
            player_health = 100
        player_info[1] = player_health
        print("You used a Healing Potion!")
        print("Health restored: 25")
        print(f"Current Health: {player_health}")
        print(f"Health Potions Remaining: {len(player_inventory)}")
        print()

def empty_room(player_info, player_inventory, rooms_explored):
    print()
    room = random.randint(1,3)
    if room == 1:
        print("You are in an empty room...")
    elif room == 2:
        print("Just a dusty old room...")
    elif room == 3:
        print("Nothing in this room...")
    print()
    game_choice(player_info, player_inventory, rooms_explored)

def win(player_info, player_inventory, rooms_explored):
    print("================================")
    print("    CONGRATULATIONS!            ")
    print("================================")
    print()
    print(f"{player_info[0]} has escaped the dungeon!")
    print(f"Rooms Explored: {rooms_explored[0]}")
    print(f"Remaining Health: {player_info[1]}")
    print(f"Total Gold: {player_info[2]}")
    print("You Win!")
    print()

    main_menu(player_info, player_inventory)

def main():
    player_info = []
    player_inventory = []
    rooms = 0
    
    main_menu(player_info, player_inventory)
        

if __name__ == "__main__":
    main()

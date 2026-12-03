import random, DungeonGame

def monster():
    monster_info = []
    monster = random.randint(1,3)
    if monster == 1:
        monster_name = "Skeleton"
        monster_health = 20
        monster_damage = random.randint(3,8)
        monster_info = [monster_name, monster_health, monster_damage]
    elif monster == 2:
        monster_name = "Zombie"
        monster_health = 30
        monster_damage = random.randint(5,10)
        monster_info = [monster_name, monster_health, monster_damage]
    elif monster == 3:
        monster_name = "Lich"
        monster_health = 40
        monster_damage = random.randint(7,12)
        monster_info = [monster_name, monster_health, monster_damage]
        
    return monster_info

def combat(player_info, player_inventory, rooms_explored, monster_info):
    player_health = int(player_info[1])
    monster_health = int(monster_info[1])
    player_gold = int(player_info[2])

    print()
    print("===== DUNGEON EXPLORER =====")
    print()
    print(f"A {monster_info[0]} appears!")

    while True:
        print()
        print(f"Your health: {player_health}")
        print(f"{monster_info[0]} health: {monster_health}")
        print()
        print("1. Attack")
        print("2. Run Away")

        command = input("Enter your choice: ")
        print()

        
        if command == "1":
                player_attack = random.randint(8,15)
                print(f"You attack the {monster_info[0]}. {player_attack} damage!")
                monster_health -= player_attack
                if monster_health <= 0:
                    print()
                    print(f"You have defeated the {monster_info[0]}!")
                    player_info[1] = player_health
                    player_info[2] = player_gold + 10
                    print(f"You found 10 gold!")
                    print(f"Total Gold: {player_info[2]}")
                    print()
                    DungeonGame.game_choice(player_info, player_inventory, rooms_explored)

                    break
                else:
                    monster_attack = monster_info[2]
                    player_health -= monster_attack
                    print(f"The {monster_info[0]} attacks! {monster_attack} damage!")
                    print()
                if player_health <= 0:
                        defeat(player_info, player_inventory, rooms_explored, monster_info)
                        break
                else:
                    continue
                      
        elif command == "2":
            
            escape = random.randint(1,2)
            if escape == 1:
                print("Could not escape!")
                monster_attack = monster_info[2]
                player_health -= monster_attack
                print(f"The {monster_info[0]} attacks! {monster_attack} damage!")
                print()
            
            elif escape == 2:
                player_info[1] = player_health
                print("You escaped!")
                print()
                DungeonGame.game_choice(player_info, player_inventory, rooms_explored)
                break
                
            if player_health <= 0:
                    defeat(player_info, player_inventory, rooms_explored, monster_info)
                    break
            else:
                continue
        else:
            print("Invalid input.")


def defeat(player_info, player_inventory, rooms_explored, monster_info): 
    print()
    print("================================")
    print("            GAME OVER           ")
    print("================================")
    print()
    print(f"{player_info[0]} has been defeated by the {monster_info[0]}!")
    print()
    print("=====Final Statistics=====  ")
    print()
    print(f"Rooms Explored: {rooms_explored[0]}")
    print(f"Remaining Health: {player_info[1]}")
    print(f"Total Gold: {player_info[2]}")
    print()
    
    DungeonGame.main_menu(player_info, player_inventory)

    
def main():
    pass


if __name__ == "__main__":
    main()
else:
    pass

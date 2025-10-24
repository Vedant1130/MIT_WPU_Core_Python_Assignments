def Monkey_Banana():

    print("\n--- Welcome to the Monkey and Banana Problem! ---")
    print("Goal: Help the monkey get the bananas hanging from the ceiling.")
    print("The monkey is at the 'door'.")
    print("A box is in the 'corner'.")
    print("The bananas are in the 'middle' of the room, on the ceiling.")
    print("-------------------------------------------------------------")
    print("Available commands:")
    print("  - 'walk to <location>' (locations: door, corner, middle)")
    print("  - 'push box to middle'")
    print("  - 'climb box'")
    print("  - 'grab bananas'")
    print("  - 'quit'")
    print("-------------------------------------------------------------")

    state = {
        'monkey_at': 'door',
        'box_at': 'corner',
        'monkey_on_box': False,
        'has_bananas': False
    }

    def print_status():
        print("\n--- Current Status ---")
        print(f"Monkey is at: {state['monkey_at']}")
        print(f"Box is at: {state['box_at']}")
        if state['monkey_on_box']:
            print("Monkey is ON the box.")
        else:
            print("Monkey is ON the floor.")
        print("----------------------")

    while not state['has_bananas']:
        print_status()
        command = input("What should the monkey do? ").lower().strip()

        if command == 'quit':
            print("The monkey gives up. Thanks for trying!")
            return

        if command.startswith("walk to"):
            destination = command.split(" to ")[-1]
            if destination in ['door', 'corner', 'middle']:
                if state['monkey_on_box']:
                    print("Invalid move: The monkey must get off the box before walking.")
                else:
                    state['monkey_at'] = destination
                    print(f"Monkey walks to the {destination}.")
            else:
                print("Invalid location. Try 'door', 'corner', or 'middle'.")

        elif command == "push box to middle":
            if state['monkey_at'] != state['box_at']:
                print("Invalid move: The monkey must be at the box to push it.")
            elif state['monkey_on_box']:
                print("Invalid move: The monkey can't push the box while standing on it.")
            elif state['box_at'] == 'middle':
                print("The box is already in the middle.")
            else:
                state['monkey_at'] = 'middle'
                state['box_at'] = 'middle'
                print("Monkey pushes the box to the middle of the room.")

        elif command == "climb box":
            if state['monkey_at'] != state['box_at']:
                print("Invalid move: The monkey is not at the box.")
            else:
                state['monkey_on_box'] = True
                print("Monkey climbs onto the box.")

        elif command == "grab bananas":
            if not state['monkey_on_box']:
                print("Invalid move: The monkey is too short. It needs to climb on the box.")
            elif state['box_at'] != 'middle':
                print("Invalid move: The box is not under the bananas.")
            else:
                state['has_bananas'] = True
                print("\n*** SUCCESS! The monkey grabs the bananas! ***")

        else:
            print("Unknown command. Please check the list of available commands.")

    print("You solved the puzzle!")

if __name__ == "__main__":
    Monkey_Banana()                        
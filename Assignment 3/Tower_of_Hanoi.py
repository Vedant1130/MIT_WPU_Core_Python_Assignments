def Hanoi():

    print("\n--- Welcome to the Interactive Tower of Hanoi! ---")
    print("Goal: Move all disks from rod A to rod C.")
    print("Rules: ")
    print("1. Move only one disk at a time.")
    print("2. A larger disk cannot be placed on a smaller disk.")
    print("--------------------------------------------------")

    while True:
        num_disks = int(input("Enter number of disks (3,4)"))
        if num_disks > 0:
            break
        else:
            print('Please enter a positive number')

    rods= {
        'A' : list(range(num_disks,0,-1)),
        'B' : [],
        'C' : []
    }

    win_condition = list(range(num_disks,0,-1))

    def print_rods():

        print(print("\n" + "="*20))
        for rod_name in ['A' , 'B' , 'C']:

            disk_str = ' ' .join(map(str,rods[rod_name]))
            print(f"Rod {rod_name}: {disk_str}")
        print("="*20)

    while True:
        print_rods()

        if rods['C'] == win_condition:
            print("\n*** Congratulations! You solved the puzzle! ***")
            break

        print("Enter your move (e.g., 'AB' to move from A to B). Type 'quit' to exit.")
        move = input("Your move: ").upper().strip()

        if move == 'QUIT':
            print("Thanks for playing!")
            break

        if len(move) != 2 or move[0]not in "ABC" or move[1] not in "ABC":
            print("Invalid input. Please use the format 'AB', 'BC', etc.")
            continue

        source_rod, dest_rod = move[0], move[1]

        if not rods[source_rod]:
            print(f"Invalid move: Source rod '{source_rod}' is empty.")
            continue

        disk_to_move = rods[source_rod][-1]

        if not rods[dest_rod] or disk_to_move < rods[dest_rod][-1]:
            # This is a valid move.
            rods[source_rod].pop()
            rods[dest_rod].append(disk_to_move)

        else:
            print(f"Invalid move: Cannot place disk {disk_to_move} on top of {rods[dest_rod][-1]}.")


if __name__ == "__main__":
    Hanoi()            

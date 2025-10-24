def Missionaries_Cannibals():

    print("\n--- Welcome to the Missionaries and Cannibals Puzzle! ---")
    print("Goal: Get all 3 missionaries (M) and 3 cannibals (C) across the river.")
    print("Rules:")
    print("1. The boat can hold at most 2 people.")
    print("2. The boat must have at least 1 person to cross.")
    print("3. On either bank, missionaries cannot be outnumbered by cannibals.")
    print("--------------------------------------------------------------------")

    state = [3, 3, 1]
    goal_state = [0, 0, 0]

    def is_valid(current_state):
        m_left, c_left, _ = current_state
        m_right = 3 - m_left
        c_right = 3 - c_left

        if (m_left > 0 and c_left > m_left) or (m_right > 0 and c_right > m_right):
            return False
        return True
    
    def print_state(current_state):
        m_left, c_left, boat_pos = current_state
        m_right = 3 - m_left
        c_right = 3 - c_left

        bank_left = f"[{'M'*m_left}{'C'*c_left}]"
        bank_right = f"[{'M'*m_right}{'C'*c_right}]"

        print("\n" + "="*35)
        if boat_pos == 1:
            print(f"Left Bank: {bank_left} ~~BOAT~~   Right Bank: {bank_right}")
        else:
            print(f"Left Bank: {bank_left}   ~~BOAT~~ Right Bank: {bank_right}")
        print("="*35)

    while True:
        print_state(state)

        if state == goal_state:
            print("\n*** Congratulations! You solved the puzzle! ***")
            break

        print("Enter move (e.g., '1M1C', '2C', '1M'). Type 'quit' to exit.")
        move_str = input("Your move: ").upper().strip()

        if move_str == 'QUIT':
            print("Thanks for playing!")
            break

        m_move = move_str.count('M')
        c_move = move_str.count('C')

        if (m_move + c_move) > 2 or (m_move + c_move) == 0:
            print("Invalid input: Boat capacity is 1 or 2 people.")
            continue

        temp_state = list(state)
        boat_pos = temp_state[2]

        if boat_pos == 1:
            if temp_state[0] < m_move or temp_state[1] < c_move:
                print("Invalid move: Not enough people on the starting bank.")
                continue

            temp_state[0] -= m_move
            temp_state[1] -= c_move
            temp_state[2] = 0
        else:
            m_right = 3 - temp_state[0]
            c_right = 3 - temp_state[1]
            if m_right < m_move or c_right < c_move:
                print("Invalid move: Not enough people on the starting bank.")
                continue
            
            temp_state[0] += m_move
            temp_state[1] += c_move
            temp_state[2] = 1

        if is_valid(temp_state):
            state = temp_state  # If valid, commit the move.
        else:
            print("\n!!! ILLEGAL MOVE !!! That would leave missionaries outnumbered. Try again.")

if __name__ == "__main__":
   Missionaries_Cannibals()                  
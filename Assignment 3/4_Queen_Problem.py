def Queens_problem():

    print("\n--- Welcome to the 4-Queens Problem Solver! ---")
    print("Finding all valid configurations for 4 queens on a 4x4 board...")

    N = 4

    board = [[0 for _ in range(N)] for _ in range(N)]

    solutions = []

    def print_solutions(board):
        solution_str = ""
        for row in board:
            solution_str += " ".join("Q" if cell == 1 else "." for cell in row) + "\n"
        solutions.append(solution_str)

    def is_safe(board,row,col):

        # Check this row on the left side
        for i in range(col):
            if board[row][i] == 1:
                return False

        # Check upper diagonal on the left side
        for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
            if board[i][j] == 1:
                return False

        # Check lower diagonal on the left side
        for i, j in zip(range(row, N, 1), range(col, -1, -1)):
            if board[i][j] == 1:
                return False

        return True
    
    def solve_util(board,col):

        if col >= N :
            print_solutions(board)
            return True
        
        res = False
        for i in range(N):
            if is_safe(board,i,col):
                board[i][col] = 1
                solve_util(board,col+1)
                board[i][col] = 0
        return res
    solve_util(board,0)

    if solutions:
        print(f"\nFound {len(solutions)} unique solutions:\n")
        for i, solution in enumerate(solutions):
            print(f"--- Solution {i+1} ---")
            print(solution)
    else:
        print("No solution exists.")        

if __name__ == "__main__":
    Queens_problem()        

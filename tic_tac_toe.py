from random import randrange

def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       " * 3, "|", sep="")
        for col in range(3):
            print("|   " + str(board[row][col]) + "   ", end="")
        print("|")
        print("|       " * 3, "|", sep="")
        print("+-------+-------+-------+")

def enter_move(board):
#     # The function accepts the board's current status, asks the user about their move, 
#     # checks the input, and updates the board according to the user's decision.
    ok = False
    while not ok: 
        move = int(input("Enter your move: "))
        ok = 1 <= move <= 9 
        if not ok:
            print("Wrong move! Repeat your input!")
            continue
        move = int(move) - 1 
        row = move // 3 
        col = move % 3
        cell = board[row][col]
        ok = cell not in ['O','X']
        if not ok:
            print("Cell already occupied. Repeat your input!")
            continue
        board[row][col] = 'O'

def make_list_of_free_fields(board):
#     # The function browses the board and builds a list of all the free squares; 
#     # the list consists of tuples, while each tuple is a pair of row and column numbers.
    free = []
    for row in range(3):
        for col in range(3):
            if board[row][col] != "O" and board[row][col]!= "X":
                free.append((row, col))
    return free


def victory_for(board, sign):
#     # The function analyzes the board's status in order to check if 
#     # the player using 'O's or 'X's has won the game
    if sign == "X":
        who = "computer"
    elif sign == "O":
        who = "player"
    # Check the rows
    for row in range(3):
        if (board[row][0]) == board[row][1] == board[row][2] == sign:
            return who
    # Check the columns
    for col in range(3):
        if (board[0][col]) == board[1][col] == board[2][col] == sign:
            return who
    if board[0][0] == board[1][1] == board[2][2] == sign: # check 1st diagonal
            return who
    elif board[0][2] == board[1][1] == board[2][0] == sign: # check 2nd diagonal
            return who
    return None 
			
def draw_move(board):
#     # The function draws the computer's move and updates the board.
    free = make_list_of_free_fields(board)
    cnt = len(free)
    if cnt > 0:
        c_move = randrange(cnt)
        row, col = free[c_move]
        board[row][col] = "X"

# The main game
board = [ [3 * j + i + 1 for i in range(3)] for j in range(3)]
board[1][1] = 'X'  # set first 'X' in the middle
free = make_list_of_free_fields(board)
player_turn = True 
while len(free):
    display_board(board)
    if player_turn:
        enter_move(board)
        victor = victory_for(board, "O")
    else: 
        draw_move(board)
        victor = victory_for(board, "X")
    if victor != None:
        break
    player_turn = not player_turn
    free = make_list_of_free_fields(board)

display_board(board)
if victor == "computer":
    print("The computer won!")
elif victor == "player":
    print("I won!")
else:
    print("It's a tie.")

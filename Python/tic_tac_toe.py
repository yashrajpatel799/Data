
# def print_board(board):
#     for row in board:
#         print(" | ".join(row))
#         print("-" * 9)

# def check_winner(board, player):
#     # Check rows, columns, and diagonals
#     for i in range(3):
#         if all([cell == player for cell in board[i]]): return True
#         if all([board[j][i] == player for j in range(3)]): return True
#     if all([board[i][i] == player for i in range(3)]): return True
#     if all([board[i][2 - i] == player for i in range(3)]): return True
#     return False

# def is_full(board):
#     return all(cell != " " for row in board for cell in row)

# def tic_tac_toe():
#     board = [[" "]*3 for _ in range(3)]
#     current_player = "X"

#     while True:
#         print_board(board)
#         print(f"Player {current_player}'s turn.")
#         try:
#             row = int(input("Enter row (0-2): "))
#             col = int(input("Enter col (0-2): "))
#             if board[row][col] != " ":
#                 print("Cell already taken. Try again.")
#                 continue
#         except (ValueError, IndexError):
#             print("Invalid input. Try again.")
#             continue

#         board[row][col] = current_player

#         if check_winner(board, current_player):
#             print_board(board)
#             print(f"Player {current_player} wins!")
#             break
#         elif is_full(board):
#             print_board(board)
#             print("It's a draw!")
#             break

#         current_player = "O" if current_player == "X" else "X"

# tic_tac_toe()


import numpy as np
board=np.array([['-','-','-'],['-','-','-'],['-','-','-']])
pp1='x'
pp2='o'
def check_rows(symbol):
     for r in range(3):
         count=0
         for c in range (3):
             if board[r][c]==symbol:
                 count+=1
         if count==3 :
             print(symbol,'won') 
             return True
     return False  
def check_cols(symbol):
     for r in range(3):
         count=0
         for c in range (3):
             if board[c][r]==symbol:
                 count+=1
         if count==3 :
             print(symbol,'won') 
             return True
     return False  
def check_diagonals(symbol):
    if board[0][2]==board[1][1] and board[1][1]==board[2][0] and board[1][1]==symbol:
        print(symbol,"won")
    if board[0][0]==board[1][1] and board[1][1]==board[2][2] and board[0][0]==symbol:
        print(symbol,"won")   
        return True
    return False     
def won(symbol):
     return check_rows(symbol) or check_cols(symbol) or check_diagonals(symbol)
def place(symbol):
    print(np.matrix(board))
    while(1):
     row=int(input('enter row - 1 or 2 or 3'))
     col=int(input('enter row - 1 or 2 or 3'))
     if row>0 and row<4 and col>0 and col<4 and board[row-1][col-1]=='-':
        break
    
     else:
         print("invalid input.please enter again")
    board[row-1][col-1] =symbol
def play():
    for turn in range(9):
        if turn%2==0:
            print(' x turn')
            place(pp1)
            if won(pp1):
                break
            else:
                print('0 turn')
                place(pp2)
                if won(pp2):
                    break
    if not(won(pp1)) and not(won(pp2)):
                print("draw")    
play()                
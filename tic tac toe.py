# tic tac toe

import random

def draw_board(board):
    # prints out the board passed in
    # numbers on board correlate to keypad (1 bottom left, 9 upper right)
    print('   |   |')
    print(' ' + board[7] + ' | ' + board[8] + ' | ' + board[9])
    print('   |   |')
    print('-----------')
    print('   |   |')
    print(' ' + board[4] + ' | ' + board[5] + ' | ' + board[6])
    print('   |   |')
    print('-----------')
    print('   |   |')
    print(' ' + board[1] + ' | ' + board[2] + ' | ' + board[3])
    print('   |   |')

def input_player_letter():
    # let player choose what letter they want to be 
    # returns list with player letter, then computer letter

    letter = ""
    while not (letter == "X" or letter == "O"):
        letter = input("Do you want to be X or O? ").upper()
    
    # first letter returned is player's letter
    if letter == "X":
        return ['X', 'O']
    else:
        return ['O', 'X']

def who_goes_first():
    # randomly choose and returns player that goes first 
    if random.randint(0, 1) == 0:
        return "computer"
    else:
        return "player"

def play_again():
    # returns True if player wants to play again, False otherwise
    return input("Do you want to play again? (yes or no) ").lower().startswith("y")

def make_move(board, letter, move):
    # sets place on board to player's move
    board[move] = letter

def is_winner(bo, le):
    '''
    Determine if a player won

    Parameters
    ----------
    bo: list
        board 
    le: string
        letter of player to check if they won
    
    Return
    ------
    True if player has won 
    '''
    return ((bo[7] == bo[8] == bo[9] == le) or  # horizontals
            (bo[4] == bo[5] == bo[6] == le) or
            (bo[1] == bo[2] == bo[3] == le) or
            (bo[7] == bo[4] == bo[1] == le) or  # verticals
            (bo[8] == bo[5] == bo[2] == le) or
            (bo[9] == bo[6] == bo[3] == le) or
            (bo[7] == bo[5] == bo[3] == le) or  # diagonals
            (bo[9] == bo[5] == bo[1] == le))

def get_board_copy(board):
    # returns a copy of the board
    dupe_board = []
    for i in board:
        dupe_board.append(i)
    return dupe_board

def is_space_free(board, move):
    # returns true if move is open on board
    return board[move] == " "

def get_player_move(board):
    # let player input their move and return move
    move = ""
    while move not in "1 2 3 4 5 6 7 8 9".split() or not is_space_free(board, int(move)):
        move = input("What is your next move? (1-9)\n")
    return int(move)

def choose_random_move_from_list(board, moves_list):
    # returns a valid move from list of moves, none if no valid moves
    # useful for computer AI 
    possible_moves = []
    for i in moves_list:
        if is_space_free(board, i):
            possible_moves.append(i)
    if len(possible_moves) != 0:
        return random.choice(possible_moves)
    else:
        return None     # empty data type
    
def get_computer_move(board, comp_letter):
    # determine where computer should move and return the move
    if comp_letter == "X":
        player_letter = "O"
    else:
        player_letter = "X"

    # first check if can win in one move
    # check all open spaces and see if any can win
    for i in range(1,10):
        copy = get_board_copy(board)
        if is_space_free(copy, i):
            make_move(copy,comp_letter,i)
            if is_winner(copy,comp_letter):
                return i
    
    # check if player can win (block move)
    # same as above but checking for player's move
    for i in range(1,10):
        copy = get_board_copy(board)
        if is_space_free(copy, i):
            make_move(copy,player_letter,i)
            if is_winner(copy,player_letter):
                return i
            
    # check for corner -> center -> side spaces
    move = choose_random_move_from_list(board, [1,3,7,9])
    if move != None:
        return move
    if is_space_free(board, 5):
        return 5
    return choose_random_move_from_list(board, [2,4,6,8])

def is_board_full(board):
    # return True if board is full, False otherwise
    for i in range(1,10):
        if is_space_free(board,i):
            return False
    return True


def main():
    print("Welcome to Tic Tac Toe!")
    while True:
        the_board = [' '] * 10
        player_letter, comp_letter = input_player_letter()
        turn = who_goes_first()
        print("The",turn,"will go first.")
        game_is_playing = True

        while game_is_playing:
            if turn == "player":    # player's turn
                draw_board(the_board)
                move = get_player_move(the_board)
                make_move(the_board,player_letter,move)
                if is_winner(the_board,player_letter):
                    draw_board(the_board)
                    print("Yay! You have won the game!")
                    game_is_playing = False
                else:
                    if is_board_full(the_board):
                        draw_board(the_board)
                        print("The game is a tie!")
                        break
                    else:
                        turn = "computer"
            else:   # computer's turn
                move = get_computer_move(the_board,comp_letter)
                make_move(the_board,comp_letter,move)
                if is_winner(the_board,comp_letter):
                    draw_board(the_board)
                    print("The computer won! You lose.")
                    game_is_playing = False
                else:
                    if is_board_full(the_board):
                        draw_board(the_board)
                        print("The game is a tie!")
                        break
                    else:
                        turn = "player"
        if not play_again():
            break

if __name__ == "__main__":
        main()



























# player v player ver (maybe keep some to make an option to let user choose p v p or computer mode)
''' 
    def intro():
        # introduce the rules of the game
        print("Hello! Welcome to this game of tic-tac-toe!")
        print()
        input("Press enter to continue. ")

    def create_grid():
        # creates playing board
        print("Here is the playing board:")
        board = [[" ", " ", " ", " "],
                [" ", " ", " ", " "],
                [" ", " ", " ", " "]]
        return board

    def symbol():
        # determines the player's symbols
        symb_1 = input("Player 1, do you want to be X or O? ").upper()
        while symb_1 != "X" and symb_1 != "O":
            print("You must input the character X or O.")
            input("Player 1, do you want to be X or O? ")
        if symb_1 == "X":
            symb_2 = "O"
            print("Player 2, you are O.")
        else:
            symb_2 = "X"
            print("Player 2, you are X.")
        input("Press enter to continue. ")
        print()
        return symb_1, symb_2

    def gameplay(board, symb_1, symb_2, count):
        # starts the game

        # decides whose turn
        if count % 2 == 0:
            player = symb_1
        elif count % 2 == 1:
            player = symb_2
        print("Player " + player + ", it's your turn now.")
        row = int(input("Pick a row: \n[upper row: enter 0, middle row: enter 1, bottom row: enter 2] "))
        col = int(input("Pick a column: \n[upper col: enter 0, middle col: enter 1, bottom col: enter 2] "))

        # Check if player's selection is out of range
        while (row > 2 or row < 0) or (col > 2 or col < 0):
            print("Number out of range. Choose again.")
            row = int(input("Pick a row: \n[upper row: enter 0, middle row: enter 1, bottom row: enter 2] "))
            col = int(input("Pick a column: \n[upper col: enter 0, middle col: enter 1, bottom col: enter 2] "))

        # check if square is already filled
        while (board[row][col] == symb_1) or (board[row][col] == symb_2):
            print("This spot is already taken. Choose another one.")
            row = int(input("Pick a row: \n[upper row: enter 0, middle row: enter 1, bottom row: enter 2] "))
            col = int(input("Pick a column: \n[upper col: enter 0, middle col: enter 1, bottom col: enter 2] "))
        
        # Place player's symbol on board
        if player == symb_1: 
            board[row][col] = symb_1
        else:
            board[row][col] = symb_2
        
        return board

    def is_full(board, symb_1, symb_2):
        count = 1
        winner = False
        # checks if the board is full
        while count < 10 and winner == False:
            gamming = gameplay(board, symb_1, symb_2, count)
            board_printed = print_board(board)

            if count == 9:
                print("The board is full. Game over.")
                if winner == False:
                    print("There is a tie.")
            
            # check if there is a winner
            winner = is_winner(board, symb_1, symb_2, count)
            count += 1
            if winner == True:
                print("Game Over.")

        report(count, winner, symb_1, symb_2)
        
    def print_board(board):
        rows = cols = len(board)
        print("---+---+---")
        for i in range(rows):
            print("", board[i][0], "|", board[i][1], "|", board[i][2])
            print("---+---+---")
        return board

    def is_winner(board, symb_1, symb_2, count):
        # checks if there is a winner
        winner = False
        
        # check rows
        for i in range(3):
            if board[i][0] == board[i][1] == board[i][2] == symb_1:
                winner = True
                print("Player " + symb_1 + ", you won!")
            elif board[i][0] == board[i][1] == board[i][2] == symb_2:
                winner = True
                print("Player " + symb_2 + ", you won!")
        
        # check cols
        for i in range(3):
            if board[0][i] == board[1][i] == board[2][i] == symb_1:
                winner = True
                print("Player " + symb_1 + ", you won!")
            elif board[0][i] == board[1][i] == board[2][i] == symb_2:
                winner = True
                print("Player " + symb_2 + ", you won!")
        
        # check diagonals
        if (board[0][0] == board[1][1] == board[2][2] == symb_1) or (board[2][0] == board[1][1] == board[2][0] == symb_1):
            winner = True
            print("Player " + symb_1 + ", you won!")
        if (board[0][0] == board[1][1] == board[2][2] == symb_2) or (board[2][0] == board[1][1] == board[2][0] == symb_2):
            winner = True
            print("Player " + symb_2 + ", you won!")

        return winner

    def report(count, winner, symb_1, symb_2):
        print("\n")
        input("Press enter to see the game summary.")
        if (winner == True) and (count % 2 == 1):
            print("Winner: Player " + symb_1)
        elif (winner == True) and (count % 2 == 0):
            print("Winner: Player " + symb_2)
        else:
            print("There is a tie.")

    def main():
        introduction = intro()
        board = create_grid()
        board_printed = print_board(board)
        symb_1, symb_2 = symbol()
        full = is_full(board, symb_1, symb_2)  # function to start game in here

    if __name__ == "__main__":
        main()
'''
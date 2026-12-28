import random
import time

FIRST_PLAYER = '❌'
LAST_PLAYER = '⭕'


class TicTacToeState:
    def __init__(self):
        self.board: list[str] = ['0️', '1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣', '6️⃣', '7️⃣', '8️⃣']
        self.turn = FIRST_PLAYER
        self.empty_tile = 9
        self.winner = None
        self.move = None

    def __str__(self):
        return self.board[0] + '|' + self.board[1] + '|' + self.board[2] + '\n' + self.board[3] + '|' + self.board[4] + '|' + self.board[5] + '\n' + self.board[6] + '|' + self.board[7] + '|' + self.board[8] + '\n'

    def copy(self):
        other = TicTacToeState()
        other.board = self.board.copy()
        other.turn = self.turn
        other.empty_tile = self.empty_tile
        return other

    def switch_turn(self):
        self.turn = LAST_PLAYER if self.turn == FIRST_PLAYER else FIRST_PLAYER

    def is_valid_move(self, move: int) -> bool:
        return 8 >= move >= 0 and (self.board[move] not in [FIRST_PLAYER, LAST_PLAYER])

    def take_turn(self, move: int):
        self.board[move] = self.turn
        self.move = move
        self.empty_tile -= 1
        self.switch_turn()

    def is_full(self):
        return self.empty_tile == 0

    def check_tie(self):
        return self.is_full() and self.winner is None

    def check_win(self, player):
        in_row = any(self.board[i:i+3] == [player]*3 for i in range(0, 9, 3))
        in_col = any(self.board[i::3] == [player]*3 for i in range(3))
        in_diagonal = self.board[0] == self.board[4] == self.board[8] == player or self.board[2] == self.board[4] == self.board[6] == player
        if in_col or in_row or in_diagonal:
            self.winner = player
            return True
        return False

    def get_next_states(self):
        next_states: list[TicTacToeState] = []
        for move in range(9):
            if self.is_valid_move(move):
                state = self.copy()
                state.take_turn(move)
                next_states.append(state)
        return next_states


class Minimax:
    @staticmethod
    def solve(state: TicTacToeState, is_maximizing: bool):
        if state.check_win(LAST_PLAYER):
            return 1000
        if state.check_win(FIRST_PLAYER):
            return -1000
        if state.is_full():
            return 0
        if is_maximizing:
            best_score = -float('inf')
            states = state.get_next_states()
            for state in states:
                score = Minimax.solve(state, False)
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            states = state.get_next_states()
            for state in states:
                score = Minimax.solve(state, True)
                best_score = min(score, best_score)
            return best_score

    @staticmethod
    def get_best_move(state: TicTacToeState):
        best_score = -float('inf')
        move = -1
        states = state.get_next_states()
        for state in states:
            score = Minimax.solve(state, False)
            if score > best_score:
                best_score = score
                move = state.move
        return move


class TicTacToeGame:
    def __init__(self):
        self.state = TicTacToeState()

    def enter_move(self):
        while True:
            move = input(f'{self.state.turn}, Please enter your move: ')
            not_int: bool = False
            for i in range(len(move)):
                if not move[i].isdigit():
                    not_int = True
                    break
            if not_int:
                print('Please enter a number!')
                continue
            move_int = int(move)
            if self.state.is_valid_move(move_int):
                return move_int
            print('Failed: out of range or reserved tile!\nTry again!')

    def start_game_with_human(self):
        print(f'\nFirst player takes {FIRST_PLAYER}, second player takes {LAST_PLAYER}:\n')
        while True:
            print(self.state)
            move: int = self.enter_move()
            self.state.take_turn(move)
            if self.state.check_win(FIRST_PLAYER):
                print(self.state)
                print(f'Player {FIRST_PLAYER} wins!')
                return
            if self.state.check_win(LAST_PLAYER):
                print(self.state)
                print(f'Player {LAST_PLAYER} wins!')
                return
            if self.state.check_tie():
                print(self.state)
                print('Draw!')
                return

    def start_game_with_computer(self):
        print(f'\nYou take {FIRST_PLAYER}, Computer takes {LAST_PLAYER}\nYou start first:\n')
        while True:
            print(self.state)
            if self.state.turn == FIRST_PLAYER:
                move: int = self.enter_move()
            else:
                print('Computer is thinking...')
                wait_time = random.uniform(1.0, 3.0)
                time.sleep(wait_time)
                move: int = Minimax.get_best_move(self.state)
            self.state.take_turn(move)
            if self.state.check_win(FIRST_PLAYER):
                print(self.state)
                print(f'{FIRST_PLAYER} wins!')
                return
            if self.state.check_win(LAST_PLAYER):
                print(self.state)
                print(f'{LAST_PLAYER} wins!')
                return
            if self.state.check_tie():
                print(self.state)
                print('Draw!')
                return


def main():
    print('======= Welcome to Tic Tac Toe =======')
    print('Do you want to play:')
    print('\t1. With another player')
    print('\t2. With the computer')
    game = TicTacToeGame()
    while True:
        try:
            choice = int(input('Please enter your choice: '))
            if choice == 1:
                game.start_game_with_human()
                return
            elif choice == 2:
                game.start_game_with_computer()
                return
            else:
                print('Please choose either 1 or 2.')
        except ValueError:
            print('Please enter a number!')


if __name__ == '__main__':
    main()

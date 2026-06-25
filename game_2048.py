"""
2048 게임 - 터미널 버전
방향키 또는 WASD로 타일을 움직여 2048을 만들어보세요!
"""

import random
import os
import sys


class Game2048:
    def __init__(self, size=4):
        self.size = size
        self.board = [[0] * size for _ in range(size)]
        self.score = 0
        self.add_new_tile()
        self.add_new_tile()

    def add_new_tile(self):
        """빈 칸에 새 타일(2 또는 4)을 추가한다."""
        empty = [(r, c) for r in range(self.size)
                 for c in range(self.size) if self.board[r][c] == 0]
        if not empty:
            return False
        r, c = random.choice(empty)
        self.board[r][c] = 4 if random.random() < 0.1 else 2
        return True

    def compress(self, row):
        """0이 아닌 값을 왼쪽으로 모은다."""
        new_row = [v for v in row if v != 0]
        new_row += [0] * (self.size - len(new_row))
        return new_row

    def merge(self, row):
        """인접한 같은 값을 합친다."""
        for i in range(self.size - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False
        for r in range(self.size):
            original = self.board[r][:]
            row = self.compress(self.board[r])
            row = self.merge(row)
            row = self.compress(row)
            self.board[r] = row
            if row != original:
                moved = True
        return moved

    def reverse(self):
        for r in range(self.size):
            self.board[r] = self.board[r][::-1]

    def transpose(self):
        self.board = [list(row) for row in zip(*self.board)]

    def move(self, direction):
        """direction: 'left', 'right', 'up', 'down'"""
        if direction == 'left':
            moved = self.move_left()
        elif direction == 'right':
            self.reverse()
            moved = self.move_left()
            self.reverse()
        elif direction == 'up':
            self.transpose()
            moved = self.move_left()
            self.transpose()
        elif direction == 'down':
            self.transpose()
            self.reverse()
            moved = self.move_left()
            self.reverse()
            self.transpose()
        else:
            moved = False
        return moved

    def has_won(self):
        return any(2048 in row for row in self.board)

    def can_move(self):
        """이동 가능한 수가 있는지 확인한다."""
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == 0:
                    return True
                if c + 1 < self.size and self.board[r][c] == self.board[r][c + 1]:
                    return True
                if r + 1 < self.size and self.board[r][c] == self.board[r + 1][c]:
                    return True
        return False

    def draw(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"\n  2048 게임  |  점수: {self.score}\n")
        line = "+------" * self.size + "+"
        print("  " + line)
        for row in self.board:
            cells = "".join(
                f"|{('' if v == 0 else str(v)).center(6)}" for v in row
            )
            print("  " + cells + "|")
            print("  " + line)
        print("\n  이동: W(↑) A(←) S(↓) D(→)  |  종료: Q\n")


def get_key():
    """한 글자 입력을 받는다 (엔터 없이, 가능한 경우)."""
    try:
        import msvcrt  # Windows
        ch = msvcrt.getch()
        try:
            return ch.decode('utf-8').lower()
        except UnicodeDecodeError:
            return ''
    except ImportError:
        import tty
        import termios  # Unix
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        return ch.lower()


def main():
    game = Game2048()
    key_map = {'w': 'up', 'a': 'left', 's': 'down', 'd': 'right'}
    won_announced = False

    while True:
        game.draw()

        if not won_announced and game.has_won():
            print("  🎉 축하합니다! 2048을 만들었어요! (계속하려면 아무 키나)")
            won_announced = True

        if not game.can_move():
            print("  💀 게임 오버! 더 이상 움직일 수 없습니다.")
            print(f"  최종 점수: {game.score}\n")
            break

        key = get_key()
        if key == 'q':
            print("\n  게임을 종료합니다. 안녕히 가세요!\n")
            break
        if key in key_map:
            if game.move(key_map[key]):
                game.add_new_tile()


if __name__ == "__main__":
    main()

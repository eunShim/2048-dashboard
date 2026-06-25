"""
2048 - Streamlit 대시보드 버전
버튼으로 조작하고, 색상 타일 보드 + 점수/통계 카드로 시각화합니다.

로컬 실행:  streamlit run streamlit_app.py
배포:       README_2048.md 참고 (Streamlit Community Cloud)
"""

import random
import streamlit as st

SIZE = 4

# 2048 공식 색상 팔레트 (배경색, 글자색)
TILE_COLORS = {
    0:    ("#cdc1b4", "#cdc1b4"),
    2:    ("#eee4da", "#776e65"),
    4:    ("#ede0c8", "#776e65"),
    8:    ("#f2b179", "#f9f6f2"),
    16:   ("#f59563", "#f9f6f2"),
    32:   ("#f67c5f", "#f9f6f2"),
    64:   ("#f65e3b", "#f9f6f2"),
    128:  ("#edcf72", "#f9f6f2"),
    256:  ("#edcc61", "#f9f6f2"),
    512:  ("#edc850", "#f9f6f2"),
    1024: ("#edc53f", "#f9f6f2"),
    2048: ("#edc22e", "#f9f6f2"),
}
DEFAULT_COLOR = ("#3c3a32", "#f9f6f2")  # 2048 초과 타일


# ─────────────────────────── 게임 로직 ───────────────────────────
def new_board():
    board = [[0] * SIZE for _ in range(SIZE)]
    add_new_tile(board)
    add_new_tile(board)
    return board


def add_new_tile(board):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if not empty:
        return False
    r, c = random.choice(empty)
    board[r][c] = 4 if random.random() < 0.1 else 2
    return True


def compress(row):
    new_row = [v for v in row if v != 0]
    new_row += [0] * (SIZE - len(new_row))
    return new_row


def merge(row):
    gained = 0
    for i in range(SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            gained += row[i]
            row[i + 1] = 0
    return row, gained


def move_left(board):
    moved = False
    gained = 0
    for r in range(SIZE):
        original = board[r][:]
        row = compress(board[r])
        row, g = merge(row)
        row = compress(row)
        board[r] = row
        gained += g
        if row != original:
            moved = True
    return moved, gained


def reverse(board):
    for r in range(SIZE):
        board[r] = board[r][::-1]


def transpose(board):
    return [list(row) for row in zip(*board)]


def move(board, direction):
    """방향을 모두 '왼쪽 이동'으로 환원해서 처리."""
    if direction == "left":
        moved, gained = move_left(board)
    elif direction == "right":
        reverse(board)
        moved, gained = move_left(board)
        reverse(board)
    elif direction == "up":
        board[:] = transpose(board)
        moved, gained = move_left(board)
        board[:] = transpose(board)
    elif direction == "down":
        board[:] = transpose(board)
        reverse(board)
        moved, gained = move_left(board)
        reverse(board)
        board[:] = transpose(board)
    else:
        moved, gained = False, 0
    return moved, gained


def can_move(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                return True
            if c + 1 < SIZE and board[r][c] == board[r][c + 1]:
                return True
            if r + 1 < SIZE and board[r][c] == board[r + 1][c]:
                return True
    return False


def has_won(board):
    return any(2048 in row for row in board)


# ─────────────────────────── 상태 관리 ───────────────────────────
def reset_game():
    st.session_state.board = new_board()
    st.session_state.score = 0
    st.session_state.moves = 0
    st.session_state.best = st.session_state.get("best", 0)


def do_move(direction):
    board = st.session_state.board
    moved, gained = move(board, direction)
    if moved:
        add_new_tile(board)
        st.session_state.score += gained
        st.session_state.moves += 1
        st.session_state.best = max(st.session_state.best, st.session_state.score)


# ─────────────────────────── 렌더링 ───────────────────────────
def render_board(board):
    cell = """
        <div style="
            background:{bg}; color:{fg};
            width:100%; aspect-ratio:1/1;
            display:flex; align-items:center; justify-content:center;
            border-radius:8px; font-size:1.9rem; font-weight:700;
            font-family:'Clear Sans','Segoe UI',sans-serif;">
            {val}
        </div>
    """
    rows_html = ""
    for row in board:
        cells = ""
        for v in row:
            bg, fg = TILE_COLORS.get(v, DEFAULT_COLOR)
            cells += f'<td style="padding:5px;width:25%;">{cell.format(bg=bg, fg=fg, val=v if v else "")}</td>'
        rows_html += f"<tr>{cells}</tr>"
    html = f"""
        <div style="background:#bbada0;padding:8px;border-radius:12px;max-width:420px;">
            <table style="width:100%;border-collapse:collapse;table-layout:fixed;">
                {rows_html}
            </table>
        </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def main():
    st.set_page_config(page_title="2048 대시보드", page_icon="🎮", layout="centered")

    if "board" not in st.session_state:
        st.session_state.best = 0
        reset_game()

    st.title("🎮 2048 대시보드")

    # ── 통계 카드 ──
    c1, c2, c3 = st.columns(3)
    c1.metric("점수", st.session_state.score)
    c2.metric("최고 점수", st.session_state.best)
    c3.metric("이동 횟수", st.session_state.moves)

    st.divider()

    left, right = st.columns([3, 2], vertical_alignment="center")

    with left:
        render_board(st.session_state.board)

    with right:
        st.caption("방향 버튼으로 조작하세요")
        _, up, _ = st.columns(3)
        up.button("⬆️", use_container_width=True, on_click=do_move, args=("up",))
        l, d, r = st.columns(3)
        l.button("⬅️", use_container_width=True, on_click=do_move, args=("left",))
        d.button("⬇️", use_container_width=True, on_click=do_move, args=("down",))
        r.button("➡️", use_container_width=True, on_click=do_move, args=("right",))
        st.write("")
        st.button("🔄 새 게임", use_container_width=True, on_click=reset_game)

    # ── 게임 상태 메시지 ──
    board = st.session_state.board
    if has_won(board):
        st.success("🎉 2048 달성! 계속 플레이할 수 있어요.")
    if not can_move(board):
        st.error(f"💀 게임 오버! 최종 점수 {st.session_state.score}점")


if __name__ == "__main__":
    main()

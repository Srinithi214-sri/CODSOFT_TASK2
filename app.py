
import streamlit as st

from logic import (
    HUMAN,
    AI,
    create_board,
    check_winner,
    is_draw,
    get_best_move,
    make_move
)

st.set_page_config(
    page_title="Tic Tac Toe",
    page_icon="🎮",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700&display=swap');

.stApp {
    background: #03082f;
}

[data-testid="stAppViewContainer"] {
    background: #03082f;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 700px;
    padding-top: 3rem;
    padding-bottom: 2rem;
}

/* Game title */
h1 {
    font-family: 'Orbitron', sans-serif !important;
    color: white !important;
    text-align: center;
    font-size: 43px !important;
    font-weight: 500 !important;
    letter-spacing: 3px;
    margin-bottom: 65px !important;
}

/* Board container */
.st-key-game_board {
    width: 100%;
}

/* Remove all vertical gaps */
.st-key-game_board [data-testid="stVerticalBlock"] {
    gap: 0 !important;
    row-gap: 0 !important;
}

/* Make all three rows equal */
.st-key-game_board [data-testid="stHorizontalBlock"] {
    width: 100% !important;
    max-width: 420px !important;
    margin: 0 auto -16px auto !important;
    gap: 0 !important;
    padding: 0 !important;
}

/* Remove column spacing */
.st-key-game_board [data-testid="column"] {
    padding: 0 !important;
    min-width: 0 !important;
    gap: 0 !important;
}

/* Game cells */
.st-key-game_board [class*="st-key-cell_"] {
    width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* Cell buttons */
.st-key-game_board [class*="st-key-cell_"] button {
    width: 100% !important;
    height: 140px !important;
    min-height: 140px !important;

    background: #121020 !important;
    color: #ffffff !important;

    border: 1px solid #ffffff !important;
    border-radius: 0 !important;

    padding: 0 !important;
    margin: 0 !important;

    display: flex !important;
    align-items: center !important;
    justify-content: center !important;

    font-family: 'Orbitron', sans-serif !important;
    font-size: 58px !important;
    font-weight: 600 !important;
}

/* Make X and O larger */
.st-key-game_board [class*="st-key-cell_"] button p {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 58px !important;
    font-weight: 600 !important;
    color: #ffffff !important;
    line-height: 1 !important;
    margin: 0 !important;
}

/* Additional text styling */
.st-key-game_board [class*="st-key-cell_"] button div {
    font-size: 58px !important;
}

/* Hover effect */
.st-key-game_board [class*="st-key-cell_"] button:hover {
    background: #242044 !important;
    border-color: white !important;
}

/* Keep selected symbols visible */
.st-key-game_board [class*="st-key-cell_"] button:disabled {
    opacity: 1 !important;
    color: white !important;
    -webkit-text-fill-color: white !important;
}

/* Game status */
.status {
    color: white;
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: 17px;
    letter-spacing: 2px;
    margin-top: 45px;
    margin-bottom: 25px;
}

/* Restart button */
.st-key-restart button {
    background: transparent !important;
    color: white !important;
    border: 1px solid white !important;
    border-radius: 5px !important;
    height: 45px !important;
    max-width: 420px;
    display: block;
    margin: 15px auto;
}

/* Restart hover */
.st-key-restart button:hover {
    background: #242044 !important;
    border-color: white !important;
}

/* Mobile responsive design */
@media (max-width: 600px) {

    .block-container {
        padding: 3rem 1rem 1rem 1rem;
    }

    h1 {
        font-size: 30px !important;
        margin-bottom: 55px !important;
    }

    .st-key-game_board [data-testid="stHorizontalBlock"] {
        max-width: 100% !important;
    }

    .st-key-game_board [class*="st-key-cell_"] button {
        height: 105px !important;
        min-height: 105px !important;
        font-size: 42px !important;
    }

    .st-key-game_board [class*="st-key-cell_"] button p {
        font-size: 42px !important;
    }

    .status {
        font-size: 14px;
    }
}
</style>
""", unsafe_allow_html=True)


# Initialize game
if "board" not in st.session_state:
    st.session_state.board = create_board()

board = st.session_state.board


# Game title
st.markdown(
    "<h1>TIC TAC TOE</h1>",
    unsafe_allow_html=True
)


# Display 3x3 game board
with st.container(key="game_board"):

    for row in range(3):

        columns = st.columns(3, gap=None)

        for col in range(3):

            position = row * 3 + col
            cell = board[position]

            with columns[col]:

                if st.button(
                    cell if cell != " " else "\u00a0",
                    key=f"cell_{position}",
                    use_container_width=True,
                    disabled=(
                        cell != " "
                        or check_winner(board) is not None
                        or is_draw(board)
                    )
                ):

                    # Human move
                    make_move(board, position, HUMAN)

                    # AI move
                    if check_winner(board) is None and not is_draw(board):

                        ai_position = get_best_move(board)

                        if ai_position is not None:
                            make_move(board, ai_position, AI)

                    st.rerun()


# Display game result
winner = check_winner(board)

if winner == HUMAN:
    status = "YOU WIN!"

elif winner == AI:
    status = "AI WINS!"

elif is_draw(board):
    status = "IT'S A DRAW!"

else:
    status = "YOUR TURN - X"


st.markdown(
    f'<div class="status">{status}</div>',
    unsafe_allow_html=True
)


# Restart game
if st.button(
    "RESTART GAME",
    key="restart",
    use_container_width=True
):

    st.session_state.board = create_board()
    st.rerun()

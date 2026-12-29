
# Tic-Tac-Toe AI

## Project Overview

Tic-Tac-Toe AI is a Python-based game where a human
player competes against an AI opponent.

The AI uses the Minimax algorithm with Alpha-Beta
Pruning to make optimal decisions.

## Features

- Interactive 3x3 Tic-Tac-Toe board
- Human vs AI gameplay
- AI powered by Minimax algorithm
- Alpha-Beta Pruning
- Win and draw detection
- Restart game option

## Technologies Used

- Python
- Streamlit
- Minimax Algorithm
- Alpha-Beta Pruning

## Algorithm

Minimax is a decision-making algorithm that evaluates
possible future moves to select the best move.

The AI tries to maximize its score while assuming
the human player tries to minimize it.

Alpha-Beta Pruning improves Minimax by skipping
branches that cannot affect the final decision.

This allows the AI to play optimally and never lose.

## Installation

Install the required dependencies:

pip install -r requirements.txt

## Run the Application

streamlit run app.py

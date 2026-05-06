from flask import Flask, request, jsonify, render_template, send_from_directory
import random
import time

app = Flask(__name__, static_folder="static", template_folder="templates")  # Corrected folders

moves = ["Rock", "Paper", "Scissor"]
winning_messages = [
    "You crushed it! 🎉",
    "Fantastic win! 🔥",
    "What a move! Well played! 😃"
]
losing_messages = [
    "Oops! Better luck next time! 😢",
    "You’ll get it next time! 💪",
    "That was close! Try again! 🏆"
]

def determine_winner(player_move, computer_move):
    if player_move == computer_move:
        return "Tie! 🤝 Try again!"
    elif (player_move == "Rock" and computer_move == "Scissor") or \
         (player_move == "Paper" and computer_move == "Rock") or \
         (player_move == "Scissor" and computer_move == "Paper"):
        return f"Player wins! {random.choice(winning_messages)}"
    else:
        return f"Computer wins! {random.choice(losing_messages)}"

@app.route("/")
def index():
    return render_template("index.html")  # Ensures Flask finds index.html in templates/

@app.route('/play', methods=['POST'])
def play_game():
    data = request.json
    player_move = data.get("move")

    if player_move not in moves:
        return jsonify({"error": "Invalid move. Use 'Rock', 'Paper', or 'Scissor'."})

    # Simulating a loading effect
    time.sleep(2)
    computer_move = random.choice(moves)
    result = determine_winner(player_move, computer_move)

    return jsonify({
        "player_move": player_move,
        "computer_move": computer_move,
        "result": result
    })
if __name__ == '__main__':
    app.run(debug=True)
print("Flask app is running...")
print("ranjit")

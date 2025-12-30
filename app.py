from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import webbrowser
import threading
import time

from initBoard import initBoard
from revealBoard import reveal

app = Flask(__name__, static_folder="build")  # React build folder
CORS(app)  # allows React to talk to Flask

# --------------------------
# Game logic
# --------------------------
def nextMove(realBoard, hiddenBoard, moveRow, moveCol):
    if hiddenBoard[moveRow][moveCol] == "B":
        return False
    elif hiddenBoard[moveRow][moveCol] >= 1:
        realBoard[moveRow][moveCol] = hiddenBoard[moveRow][moveCol]
    else:
        reveal(realBoard, hiddenBoard, moveRow, moveCol)
    return realBoard

# --------------------------
# API Endpoints
# --------------------------

# Generate a new board
@app.route("/getBoard", methods=["POST"])
def get_board():
    data = request.get_json()
    if not data or "size" not in data:
        return jsonify({"error": "Missing 'size' in request"}), 400

    size = data["size"]
    result = initBoard(size)
    return jsonify(result)

# Handle a move
@app.route("/next-move", methods=["POST"])
def handle_next_move():
    data = request.get_json()

    realBoard = data.get("realBoard")
    hiddenBoard = data.get("hiddenBoard")
    moveRow = data.get("moveRow")
    moveCol = data.get("moveCol")

    if realBoard is None or hiddenBoard is None or moveRow is None or moveCol is None:
        return jsonify({"error": "Missing parameters"}), 400

    result = nextMove(realBoard, hiddenBoard, moveRow, moveCol)
    return jsonify(result)

# --------------------------
# Serve React frontend
# --------------------------
@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_react(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.static_folder, "index.html")

def open_browser():
    time.sleep(1)  # wait a moment for the server to start
    webbrowser.open("http://127.0.0.1:5000")

# --------------------------
# Main.  they let go of magret and dump all their shopping in their sleeping area. they pretend they dont exist this startegy worked all the way of tommorow. where lilys whines  did absolutly nothing magret saying anything which did nothing. they go to so monkehy hill in the morning and have a lot of fun and accidently push magret and lily into the lake but they dont say sorry cuz they dont exist. they take the shinkanshen and magret and lily dont even have tickets. they still ignore them. delicious food lots of souviners lots of packing and they arrive at the hotel in tkoyo. magret calls the judge who finnaly agrees this is to o much however when she called david the whole family started shouting at her with chen wei being the loudest.
# --------------------------
if __name__ == "__main__":
    threading.Thread(target=open_browser).start()  # launch browser in another thread
    app.run(port=5000, debug=True)
import chess.engine
import chess.pgn

stockfish_path = r"C:\Users\Shivani L N\Desktop\chess\stockfish\stockfish-windows-x86-64-universal.exe"
with open("recent_games.pgn", encoding="utf-8") as pgn_file:
    game = chess.pgn.read_game(pgn_file)

engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)
board = game.board()

for ply, move in enumerate(game.mainline_moves(), start=1):
    san_move = board.san(move)
    board.push(move)

    info = engine.analyse(board, chess.engine.Limit(depth=12))
    score = info["score"].white()

    if ply <= 8:
        print(f"Ply {ply} ({san_move}): White score = {score}")

engine.quit()
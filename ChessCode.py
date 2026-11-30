import chess

tabuleiro = chess.Board()

tabuleiro.push_san("e4")

cavalo = chess.G8

for movimento in tabuleiro.legal_moves:
    if movimento.from_square == cavalo:
      print(movimento)
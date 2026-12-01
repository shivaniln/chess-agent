import requests

url="https://api.chess.com/pub/player/shinejghafa/games/archives"
headers={"User-Agent": "chess-agent"}

response=requests.get(url,headers=headers)
print("Status:", response.status_code)

data=response.json()

latest_month_url=data["archives"][-1]
print("Latest month URL:", latest_month_url)

month_response=requests.get(latest_month_url,headers=headers)
month_data=month_response.json()

games=month_data["games"]
print("Number of games:", len(games))

last_game=games[-1]
pgn_text=last_game.get("pgn"," No PGN available")

pgn_list=[]

for game in games:
    if "pgn" in game:
        pgn_list.append(game["pgn"])

all_pgn="\n\n".join(pgn_list)

with open("recent_games.pgn", "w", encoding="utf-8") as f:
    f.write(all_pgn)

print("Saved", len(pgn_list), "games to recent_games.pgn")


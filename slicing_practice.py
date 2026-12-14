looping = True
games = ["Roblox", "GTAVI", "Chess", "Valorant", "Minecraft"]
print(games)
while looping:
    start = int(input("Which game would u want to start printing at?: ").strip())
    end = int(input("Which game would you like to stop printing at?: ").strip())
    print(games[start:end])
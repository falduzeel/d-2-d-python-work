ships = {
    "Vikrant": "Carrier",
    "Kolkata": "Destroyer", 
    "Kalvari": "Submarine"
}

while True:
    print("\n1. List  2. Add  3. Quit")
    c = input("-> ")
    
    if c == "1":
        for s, t in ships.items():
            print(f"{s}: {t}")
    elif c == "2":
        ships[input("Ship: ")] = input("Type: ")
        print("OK!")
    elif c == "3":
        break
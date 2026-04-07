def display_state(LM, LC, RM, RC, boat): 
    print(f"Left bank : {LM} Missionaries, {LC} Cannibals") 
    print(f"Right bank: {RM} Missionaries, {RC} Cannibals") 
    print(f"Boat currently on the {boat} side") 
def missionaries_cannibals(): 
    LM, LC, RM, RC = 3, 3, 0, 0 
    boat = "left" 
    display_state(LM, LC, RM, RC, boat) 
steps = [ 
        ("C", "C"),   # 2 Cannibals -> right 
        ("C",),       # 1 Cannibal <- left 
        ("C", "C"),   # 2 Cannibals -> right 
        ("C",),       # 1 Cannibal <- left 
        ("M", "M"),   # 2 Missionaries -> right 
        ("M", "C"),   # 1 Missionary + 1 Cannibal <- left 
        ("M", "M"),   # 2 Missionaries -> right 
        ("C",),       # 1 Cannibal <- left 
        ("C", "C") , 
        ("C",), 
        ("C","C")     # 2 Cannibals -> right (all crossed safely) 
    ] 
    for idx, move in enumerate(steps, start=1): 
        if boat == "left": 
            for person in move: 
                if person == "M": 
                    LM -= 1; RM += 1 
                else: 
                    LC -= 1; RC += 1 
            boat = "right" 
        else: 
            for person in move: 
                if person == "M": 
                    RM -= 1; LM += 1 
                else: 
                    RC -= 1; LC += 1 
            boat = "left" 
 
        print(f"\nStep {idx}: Boat carries {move}") 
        display_state(LM, LC, RM, RC, boat)
 
missionaries_cannibals()

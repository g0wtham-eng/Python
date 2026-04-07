room = [
    [1, 0, 1],
    [0, 1, 0],
    [1, 0, 1]
]
x, y = 0, 0

rows = len(room)
cols = len(room[0])

def clean_room(room, x, y):
    print("Initial Room State:")
    for row in room:
        print(row)

    print("\nCleaning Process:\n")
    
    for i in range(rows):
        for j in range(cols):
            if room[x][y] == 1:
                print(f"Cleaning cell ({x},{y})")
                room[x][y] = 0
            else:
                print(f"Cell ({x},{y}) already clean")
            if y < cols - 1:
                y += 1
            elif x < rows - 1:
                x += 1
                y = 0

    print("\nFinal Room State:")
    for row in room:
        print(row)

clean_room(room, x, y)

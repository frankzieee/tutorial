



grid = [["." for _ in range(7)] for _ in range(6)]

def print_grid(grid): 
    for row in grid: 
        print(" ".join(row))
    print()

def print_X(col):
    for row in range(5, -1, -1):
        if grid[row][col] == '.': 
            grid[row][col] = 'X'
            return
    print("Column full!")

def print_O(col):
    for row in range(5, -1, -1):
        if grid[row][col] == '.': 
            grid[row][col] = 'O'
            return
    print("Column full!")

def X_turn():
    col = int(input("Which column? (0-6): "))
    print_X(col)
    print_grid(grid)

def O_turn():
    col = int(input("Which column? (0-6): "))
    print_O(col)
    print_grid(grid)

    

def main():
    while True: 
        X_turn()
        O_turn()

main()
from itertools import combinations, permutations

items = [
    ('r', 3, 25), 
    ('p', 2, 15),
    ('a', 2, 15),
    ('m', 2, 20),
    ('i', 1, 5),
    ('k', 1, 15),
    ('x', 3, 20),
    ('t', 1, 25),
    ('f', 1, 15),
    ('d', 1, 10),
    ('s', 2, 20),
    ('c', 2, 20)
]

WIDTH = 3
HEIGHT = 3
TOTAL_SIZE = WIDTH * HEIGHT
START_POINTS = 15


def items_size(items, width, height):
    backpack = [['' for _ in range(width)] for _ in range(height)]
    sorted_items = sorted(items, key=lambda x: x[1], reverse=True)
    for item in sorted_items:
        symbol, size, points = item
        placed = False
        for row in range(height):
            for col in range(width - size + 1):
                can_place = True
                for i in range(size):
                    if col + i >= width or backpack[row][col + i] != '':
                        can_place = False
                        break
                if can_place:
                    for i in range(size):
                        backpack[row][col + i] = symbol
                    placed = True
                    break
            if placed:
                break
        if not placed:
            return False, None
    return True, backpack


best_combination = []
best_score = -1000
optimal_best_backpack = None



for i in range(1, len(items) + 1):
    for combo in combinations(items, i):
        total_size = sum(item[1] for item in combo)
        fits, backpack = items_size(combo, WIDTH, HEIGHT)
        
        if fits:
            score = START_POINTS
            names_of_stuff = [item[0] for item in combo]
            for item in items:
                if item[0] in names_of_stuff:
                    score += item[2]
                else:
                    score -= item[2]
            
            if score > best_score:
                best_score = score
                best_combination = list(combo)
                optimal_best_backpack = backpack


backpack = [['[ ]' for _ in range(WIDTH)] for _ in range(HEIGHT)]
for row in range(HEIGHT):
    for col in range(WIDTH):
        backpack[row][col] = f'[{optimal_best_backpack[row][col]}]'

print(" ")
for row in backpack:
    print(' '.join(row))
names_of_stuff = [item[0] for item in best_combination]
taken_points = sum(item[2] for item in items if item[0] in names_of_stuff)
left_points = sum(item[2] for item in items if item[0] not in names_of_stuff)

print(f"\nОчки выживания: {best_score}")
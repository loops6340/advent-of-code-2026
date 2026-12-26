# XD EL MAS HORRIBLE
TREE = "#"
DIRT = "."
COORD_X = 0
COORD_Y = 1
def get_input_lines():
    with open("./input.txt") as f:
        return f.readlines()


def get_total_trees(input_lines, tree_coords_list):
    total_trees = 0
    for tree_list_idx, current_tree in enumerate(tree_coords_list):
        for possible_right_tree_list_idx in range(tree_list_idx + 1, len(tree_coords_list)):
            next_tree = tree_coords_list[possible_right_tree_list_idx]
            if current_tree[COORD_Y] == next_tree[COORD_Y]:
                distance = next_tree[COORD_X] - current_tree[COORD_X]
                try:

                    left_bottom_cell = input_lines[current_tree[COORD_Y] + distance][current_tree[COORD_X]]

                    if left_bottom_cell == TREE: 
                        try:
                            right_bottom_cell = input_lines[current_tree[COORD_Y] + distance][current_tree[COORD_X] + distance]
                            if right_bottom_cell == TREE:
                                total_trees += 1
                        except:
                            continue
                except:
                    continue
    return total_trees
class Program:

    def __init__(self, input_lines: list[str]):
        self.input_lines = input_lines

        self.map = []
        for line in input_lines:
            for char in line:
                if char != '\n':
                    self.map.append(char)
        self.size = len(input_lines[0]) - 1 # ese -1 es el \n


    def get_total_squares_w_rotations(self):
        total_squares = 0
        for cell_idx, cell in enumerate(self.map):
            for next_x_cell_idx in range(cell_idx, cell_idx + (self.size - (cell_idx % self.size))):
                distance =  next_x_cell_idx - cell_idx
                if distance == 0:
                    continue
                coords = {
                    "left_top": cell_idx,
                    "right_top": next_x_cell_idx,
                    "left_bottom": (self.size * distance) + cell_idx,
                    "right_bottom": (self.size * distance) + next_x_cell_idx,
                }

                if coords["left_bottom"] >= len(self.map):
                    continue

                while coords["left_bottom"] != cell_idx:
                    is_square = True
                    for coord in coords:
                        if self.map[coords[coord]] != TREE:
                            is_square = False


                    coords["left_top"] += 1
                    coords["right_top"] += self.size
                    coords["left_bottom"] -= self.size
                    coords["right_bottom"] -= 1
                    
                    if is_square: 
                        total_squares += 1
        return total_squares
                


            
def main():
    
    input_lines = get_input_lines()
    tree_coords_list: list[tuple[int, int]] = list()
    for row_idx, row in enumerate(input_lines):
        for col in range(len(row)):
            if row[col] == TREE:
                tree_coords_list.append((col, row_idx))

    total_trees = get_total_trees(input_lines, tree_coords_list)
    print(f"total trees: {total_trees}")
    
    program = Program(input_lines)
    total_squares = program.get_total_squares_w_rotations()
    print(f"total_squares: {total_squares}")

if __name__ == "__main__":
    main()
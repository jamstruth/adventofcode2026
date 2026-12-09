import os

INPUT_FOLDER = 'puzzle_inputs'
INPUT_FILE = os.path.join(INPUT_FOLDER, 'day3.txt')

def get_trees_line(line):
    return [i for i, val in enumerate(line) if val == '#']

def calculate_grid_aligned_squares(forest_map):
    # Find where the trees are in each line
    tree_indices = [get_trees_line(line) for line in forest_map]
    number_of_squares = 0
    for current_y, tree_line in enumerate(tree_indices):
        # For each pair of trees left to right calculate distance between them and
        # check if there are trees at those Xs in corresponding Y by distance
        remaining_trees = tree_line[:]
        for current_tree in tree_line[:-1]:
            remaining_trees.remove(current_tree)
            for next_tree in remaining_trees:
                square_size = next_tree - current_tree
                next_y = current_y + square_size

                # If no corresponding Y then continue
                if next_y > len(forest_map[0]) - 1:
                    continue

                if current_tree in tree_indices[next_y] and next_tree in tree_indices[next_y]:
                    number_of_squares += 1
    return number_of_squares

def calculate_squares_any_rotations(forest_map):
    tree_indices = [get_trees_line(line) for line in forest_map]
    number_of_rows = len(forest_map[0])
    print(f'Number of Rows: {number_of_rows}')
    number_of_squares = 0
    for current_y, tree_line in enumerate(tree_indices):
        # Need to consider all remaining trees in the lines below now
        remaining_tree_lines = tree_indices[current_y:]
        for current_tree in tree_line:
            # Discount any trees with an index less than mine as the top-right
            for y_distance, next_tree_line in enumerate(remaining_tree_lines):
                considerable_next_trees = [tree for tree in next_tree_line if tree > current_tree]
                for next_tree in considerable_next_trees:
                    # get X distance
                    x_distance = next_tree - current_tree
                    expected_bottom_left_x = current_tree - y_distance
                    expected_bottom_left_y = current_y + x_distance
                    print(f'Expected Bottom left: [{expected_bottom_left_x}, {expected_bottom_left_y}]')
                    if ((expected_bottom_left_x >= 0 and expected_bottom_left_y < number_of_rows) and
                            (expected_bottom_left_x in tree_indices[expected_bottom_left_y])):
                        # Check bottom Right
                        expected_bottom_right_x = next_tree - y_distance
                        expected_bottom_right_y = (current_y + y_distance) + x_distance
                        print(f'Expected Bottom right: [{expected_bottom_right_x}, {expected_bottom_right_y}]')
                        if ((expected_bottom_right_x >= 0 and expected_bottom_right_y < number_of_rows) and
                                (expected_bottom_right_x in tree_indices[expected_bottom_right_y])):
                            print(f'Hit!')
                            number_of_squares += 1
    return number_of_squares



with open(INPUT_FILE) as f:
    # Read in each character
    input_forest_map = [list(line) for line in f.read().splitlines()]
    print(f'Input Map - Max X: {len(input_forest_map[0])} Max Y: {len(input_forest_map[0])}')
    squares_in_map = calculate_grid_aligned_squares(input_forest_map)
    print(f'Number of grid-aligned squares: {squares_in_map}')
    rotated_squares_in_map = calculate_squares_any_rotations(input_forest_map)
    print(f'Number of rotated squares: {rotated_squares_in_map}')
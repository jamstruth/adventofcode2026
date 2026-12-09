import os

INPUT_FOLDER = 'puzzle_inputs'
INPUT_FILE = os.path.join(INPUT_FOLDER, 'day2.txt')

WAYPOINT_ORDER = ['r', 'o', 'y', 'g', 'b', 'v']
TOTAL_POINTS = len(WAYPOINT_ORDER)


# Calculate Distance to next waypoint with wraparound
def calculate_distance(current_waypoint, target_waypoint):
    current_index = WAYPOINT_ORDER.index(current_waypoint)
    target_index = WAYPOINT_ORDER.index(target_waypoint)
    if target_index > current_index:
        return target_index - current_index
    else:
        return TOTAL_POINTS - (current_index - target_index)

def calculate_distance_for_program(starting_point, program):
    current_waypoint = starting_point
    distance = 0
    for target_waypoint in program:
        delta = calculate_distance(current_waypoint, target_waypoint)
        distance += delta
        current_waypoint = target_waypoint
    return distance

# Rearrange an input list of points to go as far as possible
def rearrange_for_as_far_as_possible(starting_point, input_points):
    # Count number of each waypoint
    # We basically want to repeat as many of the same item in a row
    waypoint_counts = {}
    for waypoint in input_points:
        if waypoint not in waypoint_counts:
            waypoint_counts[waypoint] = 1
        else:
            waypoint_counts[waypoint] += 1
    current_waypoint = starting_point
    used_waypoints = [starting_point]
    unused_waypoints = list(waypoint_counts.keys())
    unused_waypoints.remove(current_waypoint)
    while len(unused_waypoints) > 0:
        # Get next best distance
        distances = [calculate_distance(current_waypoint, item) for item in unused_waypoints]
        max_distance_index = distances.index(max(distances))
        used_waypoints.append(unused_waypoints.pop(max_distance_index))
    final_program = []
    for waypoint in used_waypoints:
        final_program += [waypoint] * waypoint_counts[waypoint]
    return final_program


with open(INPUT_FILE) as f:
    # Read in each character
    input_program = list(f.read())
    initial_program_distance = calculate_distance_for_program('r', input_program)
    print(f'Initial Distance starting from R: {initial_program_distance}')
    new_program = rearrange_for_as_far_as_possible('r', input_program)
    print(new_program)
    new_program_distance = calculate_distance_for_program('r', new_program)
    print(f'Distance for Rearranged Program starting from R: {new_program_distance}')



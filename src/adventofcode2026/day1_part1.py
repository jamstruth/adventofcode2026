import os


# Identify the most common IDs in a file and multiply

def count_numbers(numbers):
    result = {}
    for number in numbers:
        if number not in result:
            result[number] = 1
        else:
            result[number] += 1
    return result

INPUT_FOLDER = 'puzzle_inputs'
INPUT_FILE = os.path.join(INPUT_FOLDER, 'day1.txt')

with open(INPUT_FILE) as f:
    input_ids = f.read().splitlines()
    input_ids = list(map(int, input_ids))
    count_of_ids = count_numbers(input_ids)
    results_by_frequency = sorted(count_of_ids.items(), key=lambda item: item[1], reverse=True)
    print(results_by_frequency)
    top_three_ids = list(map(lambda item: item[0], results_by_frequency[:3]))
    bottom_three_ids = list(map(lambda item: item[0], results_by_frequency[-3:]))
    print(f'Bottom Three Ids: {bottom_three_ids}')
    # Multiply the top 3 together
    top_number = top_three_ids[0] * top_three_ids[1] * top_three_ids[2]
    print(f'Top Three Ids Multiplied: {top_number}')
    bottom_number = bottom_three_ids[0] * bottom_three_ids[1] * bottom_three_ids[2]
    print(f'Bottom Three Ids Multiplied: {bottom_number}')
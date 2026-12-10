import os

class Day4:
    INPUT_FOLDER = 'puzzle_inputs'

    def __init__(self, input_file_name):
        self.inputs = self.get_inputs(input_file_name)


    def get_inputs(self, input_file_name):
        input_file = os.path.join(self.INPUT_FOLDER, input_file_name)
        result = []
        with open(input_file) as file:
            result = file.read().splitlines()
        return result


    def calculate_min_instructions_all_separate_barcodes(self):
        results = [self.minimum_instruction_length_for_code(input) for input in self.inputs]
        return sum(results)

    def calculate_min_instructions_all_one_barcode(self):
        # Combine all lines into 1 big barcode
        big_barcode = ''.join(self.inputs)
        print(len(big_barcode))
        return self.minimum_instruction_length_for_code(big_barcode)


    WILDCARD = '?'

    def minimum_instruction_length_for_code(self, incomplete_barcode):
        barcode_length = len(incomplete_barcode)
        unknown_letters = len([letter for letter in incomplete_barcode if letter == self.WILDCARD])
        used_letters = set([letter for letter in incomplete_barcode if letter != self.WILDCARD])

        if unknown_letters == barcode_length or len(used_letters) == 1:
            return 1

        minimum_length = len(used_letters)
        while minimum_length < barcode_length:
            success = self.check_min_length_for_code(minimum_length, incomplete_barcode)
            if success:
                return minimum_length
            else:
                minimum_length += 1

        return barcode_length

    def check_min_length_for_code(self, length, incomplete_barcode):
        # Chunk into blocks of that length
        chunks = self.chunkstring(incomplete_barcode, length)
        # Check each chunk for how many letters are at each position
        success = True
        for i in range(length):
            # Get distinct letters at this stage in the chunk
            letters_at_position = set([chunk[i] if len(chunk) > i else None for chunk in chunks])
            letters_at_position.discard(self.WILDCARD)
            letters_at_position.discard(None)
            if len(letters_at_position) > 1:
                # This length has failed, need to move on
                success = False
                break
        return success

    # Source - https://stackoverflow.com/a/18854817
    # Posted by rlms, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-10, License - CC BY-SA 3.0
    def chunkstring(self, input, length):
        return [input[0 + i:length + i] for i in range(0, len(input), length)]


part1_result = Day4('day4.txt').calculate_min_instructions_all_separate_barcodes()
print(f'Part 1: {part1_result}')
part2_result = Day4('day4.txt').calculate_min_instructions_all_one_barcode()
print(f'Part 2: {part2_result}')
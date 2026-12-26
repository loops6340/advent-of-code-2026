road = "roygbv"

def steps_to(instruction: str, start_i: str):
    steps = 0
    while True:
        color = road[start_i % len(road)]
        if color == instruction and steps != 0:
            break
        steps += 1
        start_i += 1
    return steps

def get_aparitions_of_instructions(instructions: str):
    instructions_dict: dict[str, int] = dict()
    for instruction in instructions:
        if instructions_dict.get(instruction) == None:
            instructions_dict[instruction] = 1
        else:
            instructions_dict[instruction] += 1
    return instructions_dict

def get_bigger_steps(instructions: str):
    instructions_dict = get_aparitions_of_instructions(instructions)
    i = 0
    while True:
        bigger = 0
        bigger_instruction = ""
        for instruction in road:
            if instructions_dict.get(instruction) == None:
                continue
            steps_to_instruction = steps_to(instruction, i)
            if bigger < steps_to_instruction and instructions_dict[instruction] != 0:
                bigger = steps_to_instruction
                bigger_instruction = instruction
        instructions_dict[bigger_instruction] -= 1
        i += bigger

        continue_loop = False

        for instruction_in_dict in instructions_dict:
            if instructions_dict[instruction_in_dict] != 0:
                continue_loop = True
        if not continue_loop:
            break
    return i


def get_total_steps(instructions: str):
    total_steps = 0
    for instruction in instructions:
        total_steps += steps_to(instruction, total_steps)
    return total_steps


def main():
    instructions = None

    with open("input.txt") as f:
        instructions = f.read()

    total_steps = get_total_steps(instructions)
    bigger_steps = get_bigger_steps(instructions)
    print(f"total steps: {total_steps}")
    print(f"bigger steps: {bigger_steps}")

if __name__ == "__main__":
    main()
def read_input_lines():
    with open("./input.txt") as f:
        lines = f.readlines()
        return lines

def get_numbers_aparitions(numbers_without_repetitions: set[int], lines: list[str]):
    numbers_without_repetitions_aparitions: list[int] = list()
    for idx, number in enumerate(numbers_without_repetitions):
        numbers_without_repetitions_aparitions.append(0)
        for line in lines:
            line_num = int(line)
            if line_num == number:
                numbers_without_repetitions_aparitions[idx] += 1
    return numbers_without_repetitions_aparitions

def number_exists_in_final_list(mosts_repeated_numbers: list[int], number: int):
    return (
        mosts_repeated_numbers[0] != number and 
        mosts_repeated_numbers[1] != number and
        mosts_repeated_numbers[2] != number
    )


def part_1():
    lines = read_input_lines()

    numbers_without_repetitions = set(map(lambda x: int(x), lines))
    numbers_without_repetitions_aparitions = get_numbers_aparitions(numbers_without_repetitions, lines)

    mosts_repeated_numbers = [0, 0, 0]

    for rn_idx, num in enumerate(mosts_repeated_numbers):
        biggest_aparition = 0
        biggest_number = 0
        for idx, num in enumerate(numbers_without_repetitions_aparitions):

            exists_in_rn_list = number_exists_in_final_list(mosts_repeated_numbers, list(numbers_without_repetitions)[idx])

            if biggest_aparition < num and exists_in_rn_list:
                biggest_aparition = num
                biggest_number = list(numbers_without_repetitions)[idx]

        mosts_repeated_numbers[rn_idx] = biggest_number

    multiplication = mosts_repeated_numbers[0] * mosts_repeated_numbers[1] * mosts_repeated_numbers[2]
        
    print(f"El resultado de la multiplicación de los 3 números más repetidos es de: {multiplication}")

def part_2():
    lines = read_input_lines()

    numbers_without_repetitions = set(map(lambda x: int(x), lines))
    numbers_without_repetitions_aparitions = get_numbers_aparitions(numbers_without_repetitions, lines)

    mosts_repeated_numbers = [0, 0, 0]

    for rn_idx, num in enumerate(mosts_repeated_numbers):
        lowest_aparition = 999999999 # si
        lowest_number = 0
        for idx, num in enumerate(numbers_without_repetitions_aparitions):

            exists_in_rn_list = number_exists_in_final_list(mosts_repeated_numbers, list(numbers_without_repetitions)[idx])

            if lowest_aparition > num and exists_in_rn_list:
                lowest_aparition = num
                lowest_number = list(numbers_without_repetitions)[idx]

        mosts_repeated_numbers[rn_idx] = lowest_number

    multiplication = mosts_repeated_numbers[0] * mosts_repeated_numbers[1] * mosts_repeated_numbers[2]
        
    print(f"El resultado de la multiplicación de los 3 números menos repetidos es de: {multiplication}")



def main():
    part_1()
    part_2()

if __name__ == '__main__':
    main()

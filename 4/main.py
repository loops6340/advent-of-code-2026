import sys
sys.setrecursionlimit(99999)  # Es como el meme donde bob esponja y patricio estan en la montaña rusa

# Algoritmo final
def get_input_lines():
    with open('./input.txt') as f:
        return list(map(lambda line: line.rstrip('\n'), f.readlines()))


def is_valid_pattern_jump(code: str, pattern_len: int, i = 0):
    start_i = i
    is_valid_jump = True
    selected_color = '' if code[i] == '?' else code[i]
    while i < len(code):
        if selected_color == '' and code[i] != '?':
            selected_color = code[i]
        elif selected_color != '' and code[i] != '?':
            if code[i] != selected_color:
                is_valid_jump = False
                break
        
        i += pattern_len

    if is_valid_jump:
        if pattern_len - 1 <= start_i:
            return is_valid_jump
        else:
            return is_valid_pattern_jump(code, pattern_len, start_i + 1)
    else:
        return is_valid_jump

def main_alg_3():
    lines = get_input_lines()
    total_instructions = 0
    for line in lines:
        for i in range(1, len(line) + 1):
            is_valid = is_valid_pattern_jump(line, i)
            if is_valid:
                total_instructions += i
                break
    
    print("Instrucciones totales:", total_instructions)

    total_large_code = 0
    large_code = "".join(lines)
    for i in range(1, len(large_code) + 1):
        is_valid = is_valid_pattern_jump(large_code, i)
        if is_valid:
            total_large_code += i
            break


    print("Total de instrucciones utilizadas para el código largo:", total_large_code)


# Algoritmo anterior (No funciona para la parte 2)

def is_pattern(code: str, pattern: list[str]):
    len_of_pattern = len(pattern)
    for idx, color in enumerate(code):
        if color == '?':
            continue
        if pattern[idx % len_of_pattern] != color:
            return False 
                                        
    return True   


def get_pattern_loop(code: str, different_colors: list[str], posibilities: list[list[str]] = []):
    final_posi = []
    len_of_code = len(code)
    for color in different_colors:
        valid = True

        if len(posibilities) == 0:
            final_posi.append(list(color))
            continue
        
        for posibility in posibilities:
            valid = True
            posibility_list = posibility.copy()
            posibility_list.append(color)
            if len(posibility_list) > len_of_code:
                return

            if code[len(posibility_list) - 1] != '?' and posibility_list[len(posibility_list) - 1] != code[len(posibility_list) - 1]:
                valid = False
                continue
                
            if valid:
                final_posi.append(posibility_list)
                if is_pattern(code, posibility_list):
                    return len(posibility_list)
                
    return get_pattern_loop(code, different_colors, final_posi)


def main_alg_2():
    lines = get_input_lines()
    total_instructions = 0
    for line in lines:
        different_colors = set()
        for color in line:
            if color != '?':
                different_colors.add(color)

        if len(different_colors) <= 1:
            total_instructions += 1
            continue
        instructions = get_pattern_loop(line, different_colors)
        total_instructions += instructions

    print(f"Total de instrucciones utilitzadas: {total_instructions}")

    # - Nota: El código comentado de aquí es tan ineficiente que terminará en 67 millones de años...

    # long_code = "".join(lines)

    # different_colors_lc = set()

    # for color in long_code:
    #     if color != '?':
    #         different_colors_lc.add(color)

    # long_code_pattern = get_pattern_loop(
    #         long_code, 
    #         different_colors_lc,
    # )
    # print(f"Total de instrucciones utilizadas para el código largo: {long_code_pattern}")


if __name__ == "__main__":
    main_alg_3()
    # main_alg_2()

def add_line_and_print(filename, line):
    with open(filename, 'a', encoding='utf-8') as file:
        file.write(line + '\n')
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            print(line.strip())
add_line_and_print('input.txt', 'GO')

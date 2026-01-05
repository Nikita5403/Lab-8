def read_first_n_lines(filename, n):
    with open(filename, 'r', encoding='utf-8') as file:
        return [file.readline() for _ in range(n)]
print(read_first_n_lines('input.txt', 2))

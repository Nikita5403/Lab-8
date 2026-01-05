def process_students(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as fin, \
         open(output_file, 'w', encoding='utf-8') as fout:

        for line in fin:
            parts = line.split()
            surname = parts[0]
            grades = list(map(int, parts[2:]))

            average = sum(grades) / len(grades)

            if average > 6:
                fout.write(surname + '\n')
process_students('input.txt', 'output.txt')

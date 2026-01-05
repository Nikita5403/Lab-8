def count_words(input_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        words = f.read().split()

    counts = {}
    result = []

    for word in words:
        result.append(str(counts.get(word, 0)))
        counts[word] = counts.get(word, 0) + 1

    print(' '.join(result))
count_words('input.txt')

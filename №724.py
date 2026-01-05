import random
print("Вхідні дані:")
words = input().split()
random.shuffle(words)
print("Вихідні дані:")
print(" ".join(words))

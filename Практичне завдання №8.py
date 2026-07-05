from math import factorial
from collections import Counter

word = input("Введіть слово: ")

count = Counter(word)

result = factorial(len(word))

for x in count.values():
    result //= factorial(x)

print("Кількість анаграм:", result)
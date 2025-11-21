k = int(input())
for i in range(k):
    sentence = input().lower()
    letters = set()
    for char in sentence:
        if char.isalpha():
            letters.add(char)
    is_pangram = len(letters) == 26
    print(is_pangram)


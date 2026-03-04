import timeit

def word_to_bool(word):
    return (1<<(ord(word[0]) - ord('a')) + 1<<(ord(word[1]) - ord('a')) + 1<<(ord(word[2]) - ord('a')) + 1<<(ord(word[3]) - ord('a')) + 1<<(ord(word[4]) - ord('a')))

def are_strangers(x, y):
    return (1<<(ord(x[0]) - ord('a')) + 1<<(ord(x[1]) - ord('a')) + 1<<(ord(x[2]) - ord('a')) + 1<<(ord(x[3]) - ord('a')) + 1<<(ord(x[4]) - ord('a'))) & (1<<(ord(y[0]) - ord('a')) + 1<<(ord(y[1]) - ord('a')) + 1<<(ord(y[2]) - ord('a')) + 1<<(ord(y[3]) - ord('a')) + 1<<(ord(y[4]) - ord('a'))) == 0

start = timeit.default_timer()    

words = [word for word in open("words_alpha.txt", "r").read().splitlines() if len(word) == 5 and len(set(word)) == 5]

print(f"{len(words)} 5-letter words")

pairs = []

for i, x in enumerate(words):
    if i % 100 == 0:
        print(i)
    for y in words[i:]:
        if (1<<(ord(x[0]) - ord('a')) + 1<<(ord(x[1]) - ord('a')) + 1<<(ord(x[2]) - ord('a')) + 1<<(ord(x[3]) - ord('a')) + 1<<(ord(x[4]) - ord('a'))) & (1<<(ord(y[0]) - ord('a')) + 1<<(ord(y[1]) - ord('a')) + 1<<(ord(y[2]) - ord('a')) + 1<<(ord(y[3]) - ord('a')) + 1<<(ord(y[4]) - ord('a'))) == 0:
            pairs.append((x, y))

print(f"{len(pairs)} pairs")

end = timeit.default_timer()
print(f"Time elapsed: {end - start}")

squads = []

for i, p in enumerate(pairs):
    for q in pairs[i:]:
        if are_strangers(p[0], q[0]):
            if are_strangers(p[0], q[1]):
                if are_strangers(p[1], q[0]):
                    if are_strangers(p[1], q[1]):
                        squads.append((p[0], p[1], q[0], q[1]))

print(f"{len(pairs)} squads")

quintets = []

for squad, word in zip(squads, words):
    if are_strangers(word, squad[0]):
        if are_strangers(word, squad[1]):
            if are_strangers(word, squad[2]):
                if are_strangers(word, squad[3]):
                    quintets.append((word, squad[0], squad[1], squad[2], squad[3]))

print(quintets)
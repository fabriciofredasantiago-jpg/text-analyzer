fh = open("sample.txt")
total_words = 0
total_chars = 0
word_list = []
word_counts = {}
for line in fh:
    words = line.split()
    for word in words:
        word = word.strip(",.:;!?()\"'¡¿")
        total_words = total_words + 1
        total_chars = total_chars + len(word)
        word_list.append(word)
        word_counts[word] = word_counts.get(word, 0) + 1
unique_words = len(word_counts)
average_length = round(total_chars / total_words, 2)
longest_word = None
for word in word_list:
    if longest_word is None or len(word) > len(longest_word):
        longest_word = word
bigword = None
bigcount = None
for word in word_counts:
    if bigcount is None or word_counts[word] > bigcount:
        bigword = word
        bigcount = word_counts[word]
print("=== Text Analysis Results ===")
print(f"Total words: {total_words}")
print(f"Unique words: {unique_words}")
print(f"Average word length: {average_length}")
print(f"Longest word: {longest_word}")
print(f"Most used word: {bigword} ({bigcount} times appearing)")
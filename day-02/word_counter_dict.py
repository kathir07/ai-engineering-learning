import collections

def word_counter(text_list):
    word_counts = {}

    for word in text_list:
        if word in word_counts:
            word_counts[word] += 1
        else:
             word_counts[word] = 1

    return word_counts

if __name__ == "__main__":
    text = "the cat saw the dog and the dog saw the cat"
    text_list = text.split()
    print(f"Word Splitter: {text_list}")

    word_counter_dict = word_counter(text_list)
    print(f"\nWord Count details: {word_counter_dict}")

    print(f"\nSorted by Count, Highest First: {dict(sorted(word_counter_dict.items(), reverse=True))}")





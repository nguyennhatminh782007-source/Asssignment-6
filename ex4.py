def word_frequency(text):
    words = text.lower().split()
    freq = {}

    for word in words:
        freq[word] = freq.get(word,0)+1

    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    top5 = dict(sorted_words[:5])
    total_words = len(words)
    top5_count = sum(top5.values())

    proportion = (top5_count / total_words) * 100

    print("Top 5:", top5)
    print("Total number of words:", total_words)
    print(f"Proportion: {top5_count} / {total_words} = {proportion:.2f}%")
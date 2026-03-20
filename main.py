import requests


def get_text(url: str) -> str:
    response = requests.get(url)
    return response.text


def count_words(text: str) -> dict[str, int]:
    words = text.split()

    words_frequencies = {}
    for w in words:
        if w not in words_frequencies:
            words_frequencies[w] = 0
        words_frequencies[w] += 1

    return words_frequencies


def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    text = get_text(url)
    word_counts = count_words(text)

    frequencies = {}

    with open(words_file, "r") as file:
        for line in file:
            word = line.strip()
            if word:
                frequencies[word] = word_counts.get(word, 0)

    print(frequencies)


if __name__ == "__main__":
    main()


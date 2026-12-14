
import math


def main():
    raw_text = input("Insert the text you would like to analyze: ")
    clean_words = clean_text(raw_text)
    print(clean_words)
    
    stats = get_stats(raw_text, clean_words)
    print(stats)
    
    top_wordss = top_words(clean_words)
    print(top_wordss)
    


def clean_text(raw_text):
    clean = raw_text.lower()
    clean = clean.translate(str.maketrans("", "", '.,!?;:"()'))
    clean_text = clean.split()

    return clean_text


def get_stats(raw_text, clean_words):
    tot_words = len(clean_words)
    tot_phrases = (
        raw_text.count(".")
        + raw_text.count("!")
        + raw_text.count("?")
    )

    if tot_phrases == 0:
        tot_phrases = 1

    duration_reading = math.ceil(tot_words / 200)
    length_average_phrases = tot_words / tot_phrases
    length_average_phrases = round(length_average_phrases, 1)
    
    return {
        "Total number of words": tot_words,
        "Total number of phrases": tot_phrases,  
        "Duration of reading": duration_reading, 
        "Average length of phrases": length_average_phrases

    }

def top_words(clean_words, limit=10):
    common_words = {"the", "and", "to", "a", "of", "in", "is"}
    counts = {}

    for word in clean_words:
        if word not in common_words and len(word) > 2:
            counts[word] = counts.get(word, 0) + 1

    # This block of code sorts the words by frequency from highest to lowest. 
    sorted_words = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )
    # And then returns only the top limit results.
    return sorted_words[:limit]


if __name__ == "__main__":
    main()

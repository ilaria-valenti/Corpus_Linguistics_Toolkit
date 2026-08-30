import matplotlib.pyplot as plt
import numpy as np
from nltk import FreqDist, Text
from nltk.util import ngrams
import spacy
from processing import processor
from nltk.metrics import BigramAssocMeasures
from nltk.collocations import BigramCollocationFinder

nlp = spacy.load("it_core_news_sm")

def plot_word_frequency(tokens):

    fdist = FreqDist(tokens)

    most_common = fdist.most_common(10)

    words = []
    counts = []

    for word, count in most_common:
        words.append(word)
        counts.append(count)

    plt.bar(words, counts)

    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.title("Most frequent words")

    plt.xticks(rotation=45)
    plt.show()

def bigram_frequency_plot(tokens):

    bigrams = list(ngrams(tokens, 2))
    frequencies = FreqDist(bigrams)

    most_common = frequencies.most_common(10)

    labels = []
    counts = []

    for bigram, frequency in most_common:
        labels.append(" ".join(bigram))
        counts.append(frequency)

    plt.bar(labels, counts)

    plt.xlabel("Bigrams")
    plt.ylabel("Frequency")
    plt.title("Most frequent bigrams")
    plt.xticks(rotation=45)

    plt.show()

def linguistic_annotation(text):
   
    doc = nlp(text)

    annotations = []

    for token in doc:
        annotations.append({
            "index": token.i,
            "token": token.text,
            "lemma": token.lemma_,
            "pos": token.pos_,
            "tag": token.tag_,
            "morph": str(token.morph)
        })
    
    return annotations

def concordance_analysis(word, tokens):
    text = Text(tokens)
    text.concordance(word)

def word_frequency_analysis():

    info_processed_corpora = processor()

    # create list to put filtered corpora all as one corpus
    filtered_corpus = []
    for element in info_processed_corpora:
        filtered_corpus.extend(element["filtered_tokens"])

    #words frequency
    word_freq = FreqDist(filtered_corpus)

    # Ask the user for a word
    word = input("\nEnter a word to check its frequency: ").lower()

    frequency = word_freq[word]

    print(f"\nThe word '{word}' occurs {frequency} times in the corpus.")
    

def char_frequency_analysis():

    info_processed_corpora = processor()

    # create list to put filtered corpora all as one corpus
    filtered_corpus = []
    for element in info_processed_corpora:
        filtered_corpus.extend(element["filtered_tokens"])

    #character frequency
    chars = []

    for token in filtered_corpus:
        chars.extend(token)
    char_freq = FreqDist(chars)
    
    # Ask the user for a word
    char = input("\nEnter a character to check its frequency: ").lower()

    frequency = char_freq[char]

    print(f"\nThe word '{char}' occurs {frequency} times in the corpus.")

def unigram_analysis(tokens):
    frequencies = FreqDist(tokens)


    print("UNIGRAM ANALYSIS")

    #print the most common words in order
    for unigram, frequency in frequencies.most_common(20):
        print(f"{unigram}: {frequency}")

def bigram_analysis(tokens):
    bigrams = list(ngrams(tokens, 2))
    frequencies = FreqDist(bigrams)


    print("BIGRAM ANALYSIS")

    #shows 20 most common collocations of two words
    for bigram, frequency in frequencies.most_common(20):
        print(f"{' '.join(bigram)}: {frequency}")
   

def trigram_analysis(tokens):
    trigrams = list(ngrams(tokens, 3))
    frequencies = FreqDist(trigrams)


    print("TRIGRAM ANALYSIS")

     #shows 20 most common collocations of three words
    for trigram, frequency in frequencies.most_common(20):
        print(f"{' '.join(trigram)}: {frequency}")    

def collocation_analysis(query_1, query_2, filtered_corpus):

    finder = BigramCollocationFinder.from_words(filtered_corpus)

    # Generate all consecutive word pairs
    bigram_list = list(ngrams(filtered_corpus, 2))
    
    # Count individual words
    word_freq = FreqDist(filtered_corpus)

    # Total number of bigrams
    N = len(bigram_list)

    # Frequency of the individual words
    fx = word_freq[query_1]
    fy = word_freq[query_2]

    # Frequency of the queried bigram
    O = finder.ngram_fd[(query_1, query_2)]

    # Check if the words occur in the corpus
    if fx == 0 or fy == 0:
        print("\nOne or both words do not occur in the corpus.")
        return

    # Check if the bigram occurs in the corpus
    if O == 0:
        print(f"\nThe bigram '{query_1} {query_2}' does not occur in the corpus.")
        return

    # PMI
    MI = np.log2((O * N) / (fx * fy))

    # T-score
    E = (fx * fy) / N
    t_score = (O - E) / np.sqrt(O)

    # Dice coefficient
    dice = (2 * O) / (fx + fy)

    # Log-likelihood
    log_likelihood = finder.score_ngram(
        BigramAssocMeasures.likelihood_ratio,
        query_1,
        query_2
    )

    print("\nAssociation scores:")
    print(f"PMI: {MI}")
    print(f"t-score: {t_score}")
    print(f"Dice coefficient: {dice}")
    print(f"Log-likelihood: {log_likelihood}")

#number of unique words / total words in a corpus 
def TTR_analysis(tokens):
    #set only allows words once. no repetition
    types = set(tokens)
    
    tokens_number = len(tokens)

    if tokens_number == 0:
        return 0

    return len(types) / tokens_number

def kwic_analysis(word, tokens, window=5):

    results = []

    #enumerate to keep count of the current token index 
    for i, token in enumerate(tokens):

        #when keyword found
        if token.lower() == word.lower():

            #takes right and left context counting max 5 tokens. Min index is 0  
            left = tokens[max(0, i-window):i]
            #take 5 tokens after the input word
            right = tokens[i+1:i+window+1]

            results.append(
                " ".join(left) + " | " + token + " | " + " ".join(right)
            )

    return results
    
import re
import json
import os
from nltk.tokenize import sent_tokenize
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords


def load_processed_corpora():
    # Check whether a previously processed corpus is available.
    # If the file exists, load and return its contents.
    if os.path.exists("info_processed_corpora.json"):
        with open("info_processed_corpora.json", "r", encoding="utf-8") as infile:
            return json.load(infile)

    return None


# Combine the token lists of all documents into one list.
# This is useful for analyses that need the entire corpus
def get_all_tokens(info_processed_corpora):

    all_tokens = []

    for corpus in info_processed_corpora:
        all_tokens.extend(corpus["tokens"])

    return all_tokens

def clean_corpus(text):
    # Remove double spaces
    text = re.sub(r'\s\s+', ' ', text)
    #Remove double new line
    text = re.sub(r'\n\n+', '\n', text)
    # Remove HTML <*> tags
    text = re.sub(r'<.*?>', ' ', text)

    # additional remove links
    text = re.sub(r'https?://[^\s]*', '', text)
    return text

def tokenize(text):

    sentences = sent_tokenize(text)
    words = word_tokenize(text)

    return sentences, words

def processor():
    # Load the corpus and metadata collected by the scraper.
    with open("corpus_and_metadata.json", "r", encoding='utf-8') as infile:
        json_file = json.load(infile)

    # Remove stop words
    #use a set to avoid repetition of same stop words
    stopwords_italian = set(stopwords.words("italian"))
    info_processed_corpora = []

    for element in json_file:
        filtered_corpus = []
        stop_words_in_corpus = set()
        metadata = element["metadata"]
        corpus = element["corpus"]

        #corpus cleaning
        cleaned_corpus = clean_corpus(corpus)

        # Tokenise the cleaned corpus into sentences and words.
        sentences, words = tokenize(cleaned_corpus)

        # remove punctuation
        words_without_punct = []

        for token in words:
            token = token.lower()
            #only keeps letters              
            if token.isalpha():                
                words_without_punct.append(token)

        #remove italian stopwords and store them 
        for token in words_without_punct:
            if token in stopwords_italian:
                stop_words_in_corpus.add(token)
            else:
                filtered_corpus.append(token)

        #All info are saved
        info_processed_corpora.append({
            "metadata": metadata,
            "cleaned_text": cleaned_corpus,
            "sentences": sentences,
            "tokens": words,
            "filtered_tokens": filtered_corpus,
            "number_of_words_cleaned": len(words),
            "number_of_words_filtered": len(filtered_corpus)
        })  

   

    # Save stop words
    with open("Stop_words.json", "w", encoding="utf-8") as outfile:
        # Some characters may not be ascii, because of the utf-8 encoding
        # stop_words_in_corpus is a set, needs to be a list to be saved
        json.dump(list(stop_words_in_corpus),
            outfile,
            ensure_ascii=False, indent=4)
    outfile.close()

    # Save processed corpora 
    with open("info_processed_corpora.json", "w", encoding="utf-8") as outfile:
        json.dump(info_processed_corpora,
            outfile,
            ensure_ascii=False, indent=4)
    outfile.close()

    all_filtered_tokens = []
    for corpus in info_processed_corpora:
        all_filtered_tokens.extend(corpus['filtered_tokens'])

    return info_processed_corpora

# Combine the filtered token lists of all documents into one list for corpus-level analysis.
def get_all_filtered_tokens(info_processed_corpora):
    all_filtered_tokens = []

    for element in info_processed_corpora:
        all_filtered_tokens.extend(element["filtered_tokens"])

    return all_filtered_tokens





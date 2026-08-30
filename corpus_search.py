import re
from data_analysis import linguistic_annotation 

def keyword_search(query, info_processed_corpora):

    results = []
    query = query.lower()

    for corpus in info_processed_corpora:
        #only print the sentence containing the keyword, with the metadata related to it
        matching_sentences = []

        #\b marks the boundary, so that only complete words are found
        for sentence in corpus["sentences"]:
            #handles special characters as literal 
            if re.search(r'\b' + re.escape(query) + r'\b', sentence, re.IGNORECASE):
                matching_sentences.append(sentence)

        # Search on the list of words in the corpora cleaned (punctuations and stopwords are not a keyword)
        if matching_sentences:
            results.append({
                "metadata": corpus["metadata"],
                "sentences": matching_sentences
            })
    return results

def highlight_keyword(sentence, keyword):

    # Find the keyword as a complete word and make it bold
    return re.sub(
        #pattern to find
        rf"\b({re.escape(keyword)})\b",
        #substitute the word with the highlighted version of it ( \033[1m start bold formatting | \1 keyword captured by the pattern | \033[0m end bold formatting )
        r"\033[1m\1\033[0m",
        sentence,
        flags=re.IGNORECASE
    )

def metadata_search(info_processed_corpora):
# Only certain metadata are allowed for searching, but this can be expanded
    allowed_metadata = ["title", "source", "author", "year", "genre", "license"]

    #goes on until the right input is chosen
    while True:
        metadata_type = input(
            "Metadata to search (title, source, author, year, genre, license): "
        ).lower()

        if metadata_type in allowed_metadata:
            break

        print("Invalid metadata type.")

    value = input(f"Enter value for {metadata_type}: ").lower()

    results = []

    for corpus in info_processed_corpora:

        #gets the type of metadata chosen by the user
        metadata_value = str(
            corpus["metadata"].get(metadata_type, "")
        ).lower()

        #now it looks at the value (es. year: 2023)
        if value == metadata_value:

            results.append({
                "metadata": corpus["metadata"],
                "preview": corpus["tokens"][:30]
            })

    return results


def pattern_search(parameter, info_processed_corpora):

    results = []

    for corpus in info_processed_corpora:
        # Check pattern in the entire corpus, but only display sentences  
        matching_sentences = []

        # Search for the regular expression in each sentence.
        # re.IGNORECASE makes the search case-insensitive.
        for sentence in corpus["sentences"]:
            if re.search(parameter, sentence, re.IGNORECASE):
                matching_sentences.append(sentence)

        if matching_sentences:
            results.append({
                "metadata": corpus["metadata"],
                "sentences": matching_sentences[:5]
            })
    return results

#annotationType can be one of: lemma, pos, tag, morph
def annotation_search(annotation, annotationType, info_processed_corpora):
    results = []
    
    for corpus in info_processed_corpora:
        #calls the function to perform the analysis
        analysis = linguistic_annotation(corpus["cleaned_text"])
        found_annotations = []
        for element in analysis:
            #if the element found in the corpus is equal to the one we are searching, append results
            if element[annotationType] == annotation:
                found_annotations.append(element)
        results.append({
            "metadata": corpus["metadata"],
            "annotation_analysis": found_annotations
        })
    return results







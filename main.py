from Scraper import scraper
from processing import processor, get_all_filtered_tokens, load_processed_corpora, get_all_tokens
from corpus_search import annotation_search, pattern_search, keyword_search, metadata_search, highlight_keyword
from data_analysis import word_frequency_analysis, plot_word_frequency, linguistic_annotation, collocation_analysis, unigram_analysis, bigram_analysis, trigram_analysis, char_frequency_analysis, TTR_analysis, kwic_analysis, concordance_analysis, bigram_frequency_plot



def main():

    print("Loading corpus...")

    # Try to load the already processed corpus.
    # This avoids scraping and processing the corpus every time
    info_processed_corpora = load_processed_corpora()

    # If no processed corpus is available, scrape and process the corpus for the first time
    if info_processed_corpora is None:
        print("Processed corpus not found.")
        print("Fetching...")
        scraper()

        print("Processing...")
        info_processed_corpora = processor()
    else:
        print("Processed corpus loaded from file.")

    # Create the token lists used by the different analysis functions.
    all_filtered_tokens = get_all_filtered_tokens(info_processed_corpora)
    all_tokens = get_all_tokens(info_processed_corpora)

    print("Corpora ready to be analyzed.")

    while True:

        print("\n==============================")
        print("      CORPUS TOOL")
        print("==============================")
        print("1. Re-scrape corpora from urls.txt")
        print("2. Re-Process corpora (tokenize, and cleaning)")
        print("3. Search")
        print("4. Show analysis of data")
        print("#. Exit")

        choice = input("\nChoose an option: ")

        match choice:
            #exit the program
            case "#":
                print("Goodbye!")
                break

            # Scrape the corpus again and immediately process it  
            case "1":
                print("\nUpdating corpora...\n")

                # Scrape using the URLs in urls.txt
                scraper()

                print("\nCorpora updated successfully!")

                # Process the corpora, no need to re-process manually
                info_processed_corpora = processor()

                # Update the token lists used by the analysis functions
                all_filtered_tokens = get_all_filtered_tokens(info_processed_corpora)
                all_tokens = get_all_tokens(info_processed_corpora)

                print("\nCorpora updated and processed successfully!")
                

            case "2":
                print("\nProcessing ...\n")

                info_processed_corpora = processor()

                #update tokens
                all_filtered_tokens = get_all_filtered_tokens(info_processed_corpora)
                all_tokens = get_all_tokens(info_processed_corpora)

                print("\nInfo corpora saved successfully in info_processed_corpora.json!")
                print("\nStop words saved successfully in Stop_words.json!")

            case "3":
                while True:
                    print("1. Keyword search")
                    print("2. Pattern-based search")
                    print("3. Annotation-based search")
                    print("4. Metadata-based search")
                    print("#. Go back")
                    choice = input("\nChoose an option: ")

                    match choice:
                        case "#":
                            break
                            
                        case "1":
                            print("\nKeyword search\n")
                            input_word = input("Search for keyword: ")

                            found = keyword_search(input_word, info_processed_corpora)
                            print("searching ...")

                            if not found:
                                print("No corpora found with the given word")
                            else:
                                print(f"\nFound {len(found)} matching corpora.")
                                #shows only 20 documents
                                for result in found[:20]:
                                    print(f"\nDocument: {result['metadata']['title']}")
                                    for sentence in result["sentences"]:
                                        #keyword is highlighted
                                        print(f" {highlight_keyword(sentence, input_word)}") 
                                         
                                if len(found) > 20:
                                    print(f"\nShowing first 20 results out of {len(found)}.")
                                    print("==========================") 

                        case "2":
                            print("\nPattern-based search\n")
                            input_word = input("Search for regular expression: ")

                            found = pattern_search(input_word, info_processed_corpora)
                            print("searching ...")
                            
                            if not found:
                                print("No match found.")
                            else:
                                for result in found[:20]:
                                    print(f"\nDocument: {result['metadata']['title']}")

                                    for sentence in result["sentences"]:
                                        print(f" {sentence}")

                                    print("================")

                                if len(found) > 20:
                                    print(f"\nShowing first 20 corpora out of the {len(found)} matching.")
                                    print("===================")

                        case "3":
                            print("\nLinguistic annotation search\n")

                            while True:
                                input_type = input("Type of annotation to search (allowed values are: 'lemma', 'pos', 'tag', 'morph'): ")
                                # check if annotation type is one of the possible types ('lemma', 'pos', 'tag', 'morph')
                                if input_type in ['lemma', 'pos', 'tag', 'morph']:
                                    break 
                                else:
                                    print("Invalid Type")
        
                            input_word = input("Value of the annotation to search (e.g. if type is pos, search for DET): ")

                            found = annotation_search(input_word, input_type, info_processed_corpora)

                            print("searching ...")
                            
                            if not found:
                                print("No token match the given annotation.")
                            else:
                                print("Tokens that match the given annotation")
                                for result in found[:20]:
                                    print(f"\nDocument: {result['metadata']['title']}")
                                    print(result["annotation_analysis"])
                                if len(found) > 20:
                                    print(f"\nShowing first 20 results out of {len(found)}.")
                                    print("========================") 

                        case "4":
                            print("\nMetadata-based search")
                            found = metadata_search(info_processed_corpora)
                            print("searching ...")

                            if not found:
                                print("No results found.")
                            else:
                                print(f"\nFound {len(found)} corpus/corpora:")

                                for result in found[:20]:

                                    metadata = result["metadata"]
                                
                                    print("CORPUS FOUND")

                                    # Display all available metadata.
                                    print(f"Title: {metadata['title']}")
                                    print(f"Source: {metadata['source']}")
                                    print(f"Author: {metadata['author']}")
                                    print(f"Year: {metadata['year']}")
                                    print(f"Genre: {metadata['genre']}")
                                    print(f"License: {metadata['license']}")

                                    # Display a short preview of the corpus.
                                    print("\nCorpus preview:")
                                    print(" ".join(result["preview"]))
                                    print("=======================") 

                            if len(found) > 20:
                                print(f"\nShowing first 20 results out of {len(found)}.")
                                print("=======================")    

                        case _:
                            print("Invalid option.")                       
            case "4":
                while True:
                    print("\nData analysis")
                    print("1. Frequency analysis")
                    print("2. N-gram analysis")
                    print("3. Collocation analysis")
                    print("4. Corpus analysis")
                    print("5. Linguistic annotation")
                    print("#. Go back")

                    choice = input("\nChoose an option: ")

                    match choice:

                        case "#":
                            break

                        case "1":
                            while True:
                                print("\nFrequency analysis\n")
                                print("1. Word's frequency analysis\n")
                                print("2. Character's frequency analysis\n")
                                print("#. Go back")

                                choice = input("\nChoose an option: ")
                                match choice:
                                    case "#":
                                        break
                                        
                                    case "1":
                                        print("\nWord's frequency analysis\n")
                                        word_frequency_analysis()

                                    case "2":
                                        print("\nCharacter's frequency analysis\n")
                                        char_frequency_analysis()
                                

                        case "2":
                            while True:
                                print("\nN-gram analysis")
                                print("1. Unigram analysis")
                                print("2. Bigram analysis")
                                print("3. Trigram analysis")
                                print("#. Go back")

                                choice = input("\nChoose an option: ")

                                match choice:

                                    case "#":
                                        break

                                    case "1":
                                        unigram_analysis(all_filtered_tokens)

                                        #display a frequency visualization.
                                        print("\nFrequency visualization\n")
                                        plot_word_frequency(all_filtered_tokens)

                                    case "2":
                                        bigram_analysis(all_filtered_tokens)

                                        #visualization
                                        print("\nBigram visualization\n")
                                        bigram_frequency_plot(all_filtered_tokens)

                                    case "3":
                                        trigram_analysis(all_filtered_tokens)

                                        #Visualization is too messy in my opinion for a trigram

                                    case _:
                                        print("Invalid option.")
                                                    

                            
                        case "3":

                            print("\nCollocation analysis")

                            query_1 = input("Enter the first word: ").lower()
                            query_2 = input("Enter the second word: ").lower()

                            collocation_analysis(query_1, query_2, all_filtered_tokens)

                        case "4":
                            while True:
                                print("\nCorpus analysis\n")
                                print("1. Type-Token Ratio (TTR)")
                                print("2. Concordance")
                                print("3. KWIC")
                                print("#. Go back")

                                choice = input("\nChoose an option: ")
                                match choice:
                                    case "#":
                                        break
                                        
                                    case "1":
                                        print("\nType-Token Ratio (TTR)\n")

                                        ttr = TTR_analysis(all_filtered_tokens)
                                        #only shows first 4 digits after comma
                                        print(f"TTR = {ttr:.4f}")

                                    case "2":
                                        print("\nConcordance\n")
                                        #shows context for a specific keyword using concordance function
                                        
                                        word = input("Enter a word: ").lower()
                                        concordance_analysis(word, all_filtered_tokens)

                                    case "3":
                                        print("\nKWIC\n")
                                        #Specific keyword with left and right context created by me

                                        word = input("Enter a word: ")

                                        results = kwic_analysis(word, all_tokens)

                                        print(f"\nKWIC results for '{word}':")

                                        if not results:
                                            print("No occurrences found.")
                                        else:
                                            for result in results[:20]:
                                                print(result)

                                            if len(results) > 20:
                                                print(f"\nShowing first 20 results out of {len(results)}.")

                                    case _:
                                        print("Invalid option.")

                        case "5":
                                        
                            print("\nLinguistic annotation\n")
                            print("processing...")

                            annotations = []

                            # Get annotations from all corpora using linguistic_annotation function
                            for element in info_processed_corpora:
                                corpus_annotations = linguistic_annotation(element["cleaned_text"])
                                annotations.extend(corpus_annotations)

                            if not annotations:
                                print("No annotations found.")
                            else:
                                print(f"Total annotations: {len(annotations)}")
                                # Only display the first 30 annotations to keep the output readable
                                print("\nFirst 30 annotations:\n")

                                # Print the column headers (all aligned to the left with 20 spaces between them)
                                print(f"{'TOKEN':<20} {'LEMMA':<20} {'POS':<10} {'TAG':<10} {'MORPH'}")
                                print("==================")

                                # Display at most the first 30 annotated tokens
                                for annotation in annotations[:30]:
                                    print(
                                        f"{annotation['token']:<20} "
                                        f"{annotation['lemma']:<20} "
                                        f"{annotation['pos']:<10} "
                                        f"{annotation['tag']:<10} "
                                        f"{annotation['morph']}"
                                    )

                                print("=======================")
                                print(f"Showing first { len(annotations[:30])} annotations.")
                        case _:
                            print("Invalid option.")
            case _:
                print("Invalid option.")


if __name__ == "__main__":
    main()

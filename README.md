# Project

## Project Overview

This project is a command-line corpus analysis toolkit developed in Python.

The toolkit was designed to collect, preprocess, search and analyze a corpus of Italian texts collected from online recipe blogs. The corpus contains more than 100,000 tokens and is accompanied by metadata such as title, source, author, year, genre and license.

The system provides functionality for corpus preprocessing, linguistic annotation, frequency and n-gram analysis, collocation analysis, corpus analysis, visualization, and different types of corpus search.

The project is organized into separate Python modules, with `main.py` providing the command-line interface through which the different functionalities can be accessed.

## Corpus Description

The corpus consists of Italian cooking and recipe blog posts collected from the blog "Catia in Cucina", hosted on the GialloZafferano platform.

The corpus contains approximately 100,000 tokens collected from online recipe
pages.The corpus therefore contains both traditional Italian recipes and recipes inspired by other culinary traditions, as well as vegetarian, vegan, light, and alternative versions of common dishes.

The corpus is composed of 50 URLs listed in `urls.txt`. 

Examples of texts included in the corpus are:

- I panini al latte di Martina e un anno di blog
- Hummus di ceci e carote
- Torta rustica vegana con ripieno di peperoni e patate
- Dahl di lenticchie light
- La pizza Margherita e varianti
- Scones bicolore ai lamponi e mirtilli

### Metadata

For each document, the scraper collects and stores the following metadata:

- **blog title**: the title of the source blog;
- **title**: the title of the individual post;
- **source**: the original URL;
- **author**: the author of the post;
- **year**: the publication year;
- **date**: the complete publication date;
- **genre**: the cuisine/genre information provided by the webpage;
- **license**: the copyright/license information available on the webpage.

The corpus and its metadata are stored in JSON format in
`corpus_and_metadata.json`.

### Processed Corpus

The processed corpus is stored in `info_processed_corpora.json`.

For each document, the following information is stored:

- **metadata**: the metadata associated with the original document;
- **cleaned_text**: the text after cleaning operations (e.g. punctuation removal);
- **sentences**: the result of sentence segmentation;
- **tokens**: the tokenized version of the cleaned text;
- **filtered_tokens**: tokens converted to lowercase, with punctuation and
  Italian stop words removed;
- **number_of_words_cleaned**: total number of tokens after tokenization;
- **number_of_words_filtered**: total number of tokens remaining after
  filtering.

The processed representation allows the different search and analysis functions to reuse the preprocessing results instead of processing the corpus again for every operation.

## Data Collection Approach

The corpus collection and preprocessing pipeline consists of two main stages: corpus collection and corpus preprocessing.

### 1. Corpus Collection

The URLs of the webpages are stored in the `urls.txt` file. The scraper reads the URLs and accesses each webpage using Python's `urllib` library.

`BeautifulSoup` is used to parse the HTML pages and extract the relevant textual content and metadata.

For each webpage, the scraper extracts:

- the blog title;
- the title of the individual post;
- the source URL;
- the author;
- the publication year;
- the publication date;
- the genre/cuisine information;
- the copyright/license information;
- the textual content of the webpage.

The collected data are stored in `corpus_and_metadata.json`.

### 2. Corpus Preprocessing

The raw corpus is processed using NLTK. The preprocessing pipeline consists of the following steps:

#### 1. Text cleaning

The text is cleaned by:

removing unnecessary whitespace;
removing repeated new lines;
removing HTML tags;
removing URLs.

#### 2. Sentence segmentation

The cleaned text is divided into individual sentences using NLTK's
sentence tokenizer.

#### 3. Tokenization

The cleaned text is divided into individual tokens using NLTK's word
tokenizer.

#### 4. Punctuation filtering

Tokens that are not alphabetic are removed from the filtered corpus.
This removes punctuation and other non-word elements from the data used   for frequency-based analyses.

#### 5. Stop-word removal

Italian stop words are removed using NLTK's Italian stop-word list.

The stop words encountered during processing are stored in
Stop_words.json.

For each document, the processed information is stored in info_processed_corpora.json.

The processed representation contains:

the original metadata;
the cleaned text;
the segmented sentences;
the complete token list;
the filtered token list;
the number of tokens before filtering;
the number of tokens after filtering.

Saving the processed corpus allows the system to reuse the results of the preprocessing stage for subsequent searches and analyses, instead of repeating the preprocessing every time the program is started.

## System architecture

The project is organized into separate Python modules, each responsible for a specific part of the corpus processing and analysis pipeline.

The main components are:

#### 1. main.py is the entry point of the application. It provides the command-line interface and coordinates the different components of the system.

It is responsible for:

loading the processed corpus;
starting the scraping and preprocessing pipeline when necessary;
providing the main menu;
handling user input;
calling the appropriate search and analysis functions;
updating the processed corpus after re-scraping or re-processing.

#### 2. Scraper.py is responsible for corpus collection.

It reads the URLs from urls.txt, downloads the corresponding webpages, parses their HTML structure using BeautifulSoup, extracts the relevant text and metadata, and stores the collected data in corpus_and_metadata.json.

#### 3. processing.py implements the preprocessing pipeline.

It provides functions for:

loading the processed corpus;
cleaning text;
sentence segmentation;
tokenisation;
punctuation filtering;
stop-word removal;
collecting all tokens from the corpus.

The results of the processing stage are stored in info_processed_corpora.json

#### 4. corpus_search.py contains the corpus search functionality.

It implements:

keyword search;
pattern-based/regular-expression search;
annotation-based search;
metadata-based search.

Search results are returned together with the relevant metadata and, where appropriate, the matching sentences or annotations.

#### 5. data_analysis.py contains the corpus analysis and linguistic analysis functions.

It implements:

word frequency analysis;
character frequency analysis;
unigram analysis;
bigram analysis;
trigram analysis;
collocation analysis;
Type-Token Ratio (TTR);
concordance generation;
KWIC analysis;
linguistic annotation;
frequency visualisation.

NLTK is used for most corpus and statistical analyses, while spaCy is used for linguistic annotation.

## Design Decisions

Several design decisions were made to keep the toolkit modular, reusable and easy to use from the command line.

### Modular structure

The functionality of the system is divided into different Python modules.
Each module is responsible for a specific part of the toolkit:

- `Scraper.py` handles corpus collection;
- `processing.py` handles preprocessing;
- `corpus_search.py` handles corpus searches;
- `data_analysis.py` handles corpus and linguistic analysis;
- `main.py` provides the command-line interface and connects the different
  components.

This structure makes the code easier to understand and allows individual functions to be modified without changing the whole system.

### JSON for corpus storage

JSON was chosen as the main storage format.

Two different JSON files are used:

- `corpus_and_metadata.json` stores the raw scraped texts together with their
  metadata.
- `info_processed_corpora.json` stores the processed version of the corpus,
  including cleaned texts, sentences, tokens and filtered tokens.

This separation makes it possible to keep the original scraped data separate
from the processed data.

### Preprocessing and reusable processed data

The preprocessing stage is performed separately from corpus analysis. The processed corpus is saved to `info_processed_corpora.json`, so the system can
load it directly when it is already available instead of processing the corpus every time the program starts.

If the user explicitly chooses to re-scrape or re-process the corpus, the corresponding operation can be performed again.

### Output limits

Some operations can produce a very large number of results, especially when working with a corpus of more than 100,000 tokens. To keep the command-line
output readable, search results and other potentially large outputs are limited when displayed.

The system reports the total number of matching results while displaying only a limited number of examples.

### Visualization

Matplotlib is used to provide graphical representations of frequency data.
Bar charts are used for the most frequent words and bigrams because they make
differences in frequency easier to compare.

### Different token representations

The processed corpus keeps both the original tokenised text and the filtered
tokens.

The `tokens` field preserves the output of the tokenisation step, while
`filtered_tokens` contains lowercase alphabetic tokens after punctuation and
Italian stop-word removal.

Keeping both representations allows different analyses to use the most appropriate version of the corpus. For example, frequency and n-gram analyses
use filtered tokens, while KWIC can use the original tokenised text in order to preserve more contextual information.

### Corpus domain selection

The corpus was intentionally collected from a single Italian food blog and consists mainly of recipes and cooking-related texts. This choice provides a
relatively homogeneous thematic context, making it possible to analyse recurring vocabulary, expressions and linguistic patterns.

## Features

The toolkit provides the following corpus processing, search and analysis
functionalities.

### Corpus Collection and Preprocessing

- Web scraping from a list of URLs.
- Automatic extraction of textual content and metadata.
- JSON-based corpus storage.
- Text cleaning.
- Sentence segmentation.
- Word tokenisation.
- Punctuation filtering.
- Italian stop-word removal.
- Storage of the processed corpus for reuse.

### Linguistic Annotation

The system supports linguistic annotation using spaCy. For each token, the
following information can be obtained:

- token;
- lemma;
- part of speech (POS);
- morphological tag;
- morphological features.

### Corpus Search

The toolkit provides four types of search:

- **Keyword search**: searches for a specific word and displays the sentences
  containing it.
- **Pattern-based search**: searches using regular expressions.
- **Annotation-based search**: searches for tokens matching a selected
  linguistic annotation.
- **Metadata-based search**: searches documents using metadata such as title,
  author, year, genre or license.

### Data Analysis

The toolkit supports:

- word frequency analysis;
- character frequency analysis;
- unigram analysis;
- bigram analysis;
- trigram analysis;
- collocation analysis;
- PMI;
- t-score;
- Dice coefficient;
- log-likelihood;
- Type-Token Ratio (TTR);
- concordance generation;
- KWIC analysis.

### Visualisation

The toolkit provides graphical visualizations for:

- the most frequent words;
- the most frequent bigrams.

The visualizations are generated using Matplotlib.

## Setup

1. Create a Venv
    If `py` is installed

    ```sh
    py -3.13 -m venv .env
    ```

    Otherwise make sure python 3.13 is installed and run:

    ```sh
    python -m venv .env
    ```

2. Activate venv.

    Run on terminal

    ```powershell
    .env\Scripts\activate
    ```

3. Install dependencies

    ```sh
    pip install -r requirements.txt
    ```

4. Deactivate
    To deactivate the venv run on terminal

    ```sh
    deactivate
    ```

### NOTE

***What is a VENV***
A venv is a locally defined python installation used in the scope of a project. The goal is to setup the project requirements and installation in a specific python environment (in this case in in .env folder) so the python libraries will not conflict with the global installed python environment

How the requirements.txt was created:

1. Create and activate venv
2. Installing all required Python packages using pip.
3. Creation of the file with `pip3 freeze > requirements.txt`
4. polish requirements leaving only important dependencies

## Usage instructions

After activating the virtual environment, run:

  ```sh
  python main.py
  ```

The program opens a command-line menu with the following options:

``` text
1. Re-scrape corpora from urls.txt
2. Re-process corpora
3. Search
4. Show analysis of data
#. Exit
```

### 1. Re-scrape corpora

Select: "1. Re-scrape corpora from urls.txt" to collect the webpages listed in urls.txt again.

The scraper downloads the webpages and extracts:

the text of each webpage;
title;
source URL;
author;
year;
date;
genre;
copyright/license information.

The collected data are stored in:

corpus_and_metadata.json

After scraping, the corpus is automatically processed so that the newly collected data are immediately available for search and analysis.

### 2. Re-process corpora

Select: 2. Re-Process corpora to process the currently collected corpus again.

The preprocessing pipeline includes:

text cleaning;
sentence segmentation;
tokenisation;
punctuation removal;
stop-word removal.

The processed corpus is stored in:

info_processed_corpora.json

The stop words encountered in the corpus are stored in:

Stop_words.json

### 3. Search

Select:

3. Search

to access the corpus search functions:

``` text
1. Keyword search
2. Pattern-based search
3. Annotation-based search
4. Metadata-based search
#. Go back
```

#### 1. Keyword search

Keyword search finds documents containing a specific word and displays the sentences in which the word occurs.

Example:

``` text
Keyword search

Search for keyword: zucchero

Example output:

Document: Crostatine a forma di Calza della Befana
Preparare poca glassa all’acqua, basta un cucchiaio di zucchero a velo.

Document: Scones bicolore ai lamponi e mirtilli
Per prima cosa preparare il colorante naturale, cioè la salsa di lamponi e di mirtilli...
```

The matching keyword is highlighted in the output to make it easier to identify.

Only the relevant sentences are displayed instead of the complete documents.

#### 2. Pattern-based search

Pattern-based search allows the user to search using a regular expression.

Example:

``` text
Pattern-based search

Search for regular expression: one\b   
searching ...
Document: I panini al latte di Martina e un anno di blog 

😀 Con tutto che… riguardando la mia prima foto della prima ricette … beh, un piccolissimo moto di soddisfazione me lo concedo.

Insomma, si trattava di una specie di zibaldone di ricette, tutte prese in rete, alcune comprensive delle foto.

Al momento della creazione di questo zibaldone, avevo salvato il file con il nome della primissima ricetta inserita: sapete come succede con word, vero?

Avevo fatto così, e il documento, cioè il mio zibaldone di ricette aveva preso il titolo di “Panettini al latte e miele”, la primissima ricetta salvata in quel file.

Quel documento, quel file di ricette intitolato Panettini al latte e miele di cui vi ho appena raccontato, e che conservo ancora nei miei backup, ha una data di creazione che sono andata a spulciare qualche giorno fa e che quando l’ho vista mi ha proprio fatto sorridere: 8 luglio 2007.

================

Document: Insalata di indivia e carote con vinaigrette di zaatar e limone 

Catia in cucina ricette senza sale aggiunto Cari amici, con questa insalata di indivia e carote con vinaigrette di zaatar e limone oggi prende il via su questi schermi una nuova rassegna di ricette.

È scrittore, saggista, multi-blogger, esperto di cinema e libri, vero artista della recensione cinematografica e letteraria, con una predilezione per i gialli e per i film di serie B, C, D, E, e soprattutto Z, nonché sopraffino catalogatore di tutta la filmografia “d’ammmòre” (come la chiama lui).

Avevo estrapolato una quiche lorraine e una torta al limone da un libro che mi è rimasto nel cuore, e avevo recensito con appassionato interesse il famoso Spaghetti all’assassina della Genisi, così appassionato che avevo scovato un refuso nel libro che l’autrice poi aveva corretto 🙆‍♀️ e che mi aveva per un po’ messo addosso (no, non il refuso, l’appassionato interesse) una voglia irrefrenabile di darmi all’editoria.

La mia amata, indifesa suocera, affetta da Alzheimer e quasi completamente sorda, non capiva più le trasmissioni televisive di nessun tipo e genere, perciò già da tempo era venuta meno, per noi e per lei, quella funzione di intrattenimento che la televisione aveva avuto negli anni precedenti il suo crollo.

Questi romatichelli – e sono tantissimi, un filone molto più prolifico e diffuso di quanto possa sembrare – si suddividono in sotto-generi (si dice così?).

================

Showing first 5 corpora out of the 51 matching.
```

#### 3. Annotation-based search

Annotation-based search allows the user to search according to linguistic annotations.

The supported annotation types are:

lemma
pos
tag
morph

Example:

``` text
Linguistic annotation search

Type of annotation to search
(allowed values are: 'lemma', 'pos', 'tag', 'morph'): pos

Value of the annotation to search
(e.g. if type is pos, search for DET): DET

searching ...
Tokens that match the given annotation

Document: I panini al latte di Martina e un anno di blog
TOKEN                LEMMA                POS        TAG        MORPH
==================
una                  uno                  DET        RI         Definite=Ind|Gender=Fem|Number=Sing|PronType=Art
la                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Sing|PronType=Art
un                   uno                  DET        RI         Definite=Ind|Gender=Masc|Number=Sing|PronType=Art
un                   uno                  DET        RI         Definite=Ind|Gender=Masc|Number=Sing|PronType=Art
il                   il                   DET        RD         Definite=Def|Gender=Masc|Number=Sing|PronType=Art
=======================
Showing first 5 annotations.

Document: Insalata di indivia e carote con vinaigrette di zaatar e limone
TOKEN                LEMMA                POS        TAG        MORPH
==================
questa               questo               DET        DD         Gender=Fem|Number=Sing|PronType=Dem
il                   il                   DET        RD         Definite=Def|Gender=Masc|Number=Sing|PronType=Art
questi               questo               DET        DD         Gender=Masc|Number=Plur|PronType=Dem
una                  uno                  DET        RI         Definite=Ind|Gender=Fem|Number=Sing|PronType=Art
Una                  uno                  DET        RI         Definite=Ind|Gender=Fem|Number=Sing|PronType=Art
=======================
Showing first 5 annotations.

Document: Hummus di ceci e carote
TOKEN                LEMMA                POS        TAG        MORPH
==================
le                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Plur|PronType=Art
la                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Sing|PronType=Art
ogni                 ogni                 DET        DI         Number=Sing|PronType=Ind
questa               questo               DET        DD         Gender=Fem|Number=Sing|PronType=Dem
l                    L                    DET        RD         Definite=Def|Number=Sing|PronType=Art
=======================
Showing first 5 annotations.

Document: Involtini di carne al sugo ripieni di uvetta e mandorle
TOKEN                LEMMA                POS        TAG        MORPH
==================
la                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Sing|PronType=Art
il                   il                   DET        RD         Definite=Def|Gender=Masc|Number=Sing|PronType=Art
gli                  il                   DET        RD         Definite=Def|Gender=Masc|Number=Plur|PronType=Art
mia                  mio                  DET        AP         Gender=Fem|Number=Sing|Poss=Yes|PronType=Prs
il                   il                   DET        RD         Definite=Def|Gender=Masc|Number=Sing|PronType=Art
=======================
Showing first 5 annotations.

Document: Crostatine a forma di Calza della Befana
TOKEN                LEMMA                POS        TAG        MORPH
==================
Quest’               questo               DET        DD         Number=Sing|PronType=Dem
la                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Sing|PronType=Art
le                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Plur|PronType=Art
la                   il                   DET        RD         Definite=Def|Gender=Fem|Number=Sing|PronType=Art
nostra               nostro               DET        AP         Gender=Fem|Number=Sing|Poss=Yes|PronType=Prs
=======================
Showing first 5 annotations.

Showing first 5 found corpora out of 51.
========================
```

#### 4. Metadata-based search

Metadata-based search allows the user to search for documents using one of the available metadata fields:

title
source
author
year
genre
license

Example:

``` text
Metadata to search (title, source, author, year, genre, license): year
Enter value for year: 2024
searching ...

Found 11 corpus/corpora:

CORPUS FOUND
Title: Insalata di indivia e carote con vinaigrette di zaatar e limone
Source: https://blog.giallozafferano.it/catiaincucina/...
Author: catiaincucina
Year: 2024
Genre: Cucina Internazionale
License: ...
Corpus preview:
Catia in cucina ricette senza sale aggiunto Cari amici, con questa insalata...
```

For each matching document, the tool displays its metadata and a short preview of the corpus.

### 4. Data analysis

Select:

4. Show analysis of data

to access the available analysis functions:

``` text

1. Frequency analysis
2. N-gram analysis
3. Collocation analysis
4. Corpus analysis
5. Linguistic annotation
#. Go back

```

#### 1. Frequency analysis

The frequency analysis menu provides:

``` text
1. Word's frequency analysis
2. Character's frequency analysis
#. Go back
```

For example, the user can check the frequency of a specific word:

``` text
Word's frequency analysis

Enter a word to check its frequency: sale

The word 'sale' occurs 385 times in the corpus.
```

The most frequent words can also be visualised using a bar chart.

#### 2. N-gram analysis

The N-gram analysis menu provides:

``` text
1. Unigram analysis
2. Bigram analysis
3. Trigram analysis
#. Go back
```

##### Example of bigram analysis:

``` text
BIGRAM ANALYSIS

senza sale: 179,
sale aggiunto: 111,
d autore: 103,
contenuto blog: 102,
catia cucina: 100
```

The most frequent bigrams can also be displayed using a bar chart.

#### 3. Collocation analysis

Collocation analysis calculates association measures for two words.

The system calculates:

Pointwise Mutual Information (PMI);
t-score;
Dice coefficient;
log-likelihood.

Example:

``` text
Collocation analysis

Enter the first word: senza
Enter the second word: sale


Example output:

Association scores:
PMI: 5.9057
t-score: 13.1559
Dice coefficient: 0.4754
Log-likelihood: 1314.9368
```

#### 4. Corpus analysis

The corpus analysis menu provides:

``` text
1. Type-Token Ratio (TTR)
2. Concordance
3. KWIC
#. Go back
```

##### 1. Type-Token Ratio

TTR measures lexical diversity by comparing the number of unique word types with the total number of tokens.

Example:

``` text
Type-Token Ratio (TTR)

TTR = 0.1234
```

##### 2. Concordance

Concordance generation displays occurrences of a specified word together with their surrounding context.

Example:

``` text
Concordance

Enter a word: uova

Displaying 8 of 8 matches:

a colazione salata prim ordine altro uova bacon indirizzo email pubblicato cam
sa senape claudia torta salata tonno uova daniela insalata spinaci rucola feta
lievitato arricchito burro zucchero uova quindi pratica pan brioche suddiviso
arina teglia circa usata ricetta tre uova tirare pasta sottilmente mano macchi
occorre solitamente persone impasto uova consiglio focalizzarvi pesi precisi
zionalmente credo venga usata frolla uova burro parità farina pasta frolla cla
tti veloci magari leggeri cioè senza uova senza burro molto bene trovata domen
a quando preferisco farla così senza uova servire dopo circa mezzora riposo fr
```

##### 3. KWIC

KWIC (Key Word in Context) displays a keyword together with a fixed number of words before and after it.

Example:

``` text
KWIC

Enter a word: uova

KWIC results for 'uova':

colazione salata prim ordine altro | uova | bacon indirizzo email pubblicato

senape claudia torta salata tonno | uova | daniela insalata spinaci rucola
```

The default context window contains five tokens on each side of the keyword.

#### 5. Linguistic annotation

The linguistic annotation function uses a POS-tagging and linguistic annotation model for Italian.

The generated annotations include:

- token;
- lemma;
- POS;
- tag;
- morphology.

To keep the command-line output readable, only the first 30 annotations are displayed, while the total number of annotations is also reported.

Example:

``` text
processing...
Total annotations: 100543

First 30 annotations:

TOKEN                LEMMA                POS        TAG        MORPH
==================
Catia                catia                NOUN       S          Gender=Fem|Number=Sing
in                   in                   ADP        E          
cucina               cucina               NOUN       S          Gender=Fem|Number=Sing
ricette              ricetto              ADJ        A          Gender=Fem|Number=Plur
senza                senza                ADP        E          
sale                 sale                 NOUN       S          Gender=Masc|Number=Sing
aggiunto             aggiungere           VERB       V          Gender=Masc|Number=Sing|Tense=Past|VerbForm=Part
Oggi                 oggi                 ADV        B          
non                  non                  ADV        BN         PronType=Neg
vi                   vi                   PRON       PC         Clitic=Yes|Number=Plur|Person=2|PronType=Prs
parlerò              parlare              VERB       V          Mood=Ind|Number=Sing|Person=1|Tense=Fut|VerbForm=Fin
solo                 solo                 ADV        B          
di                   di                   ADP        E          
una                  uno                  DET        RI         Definite=Ind|Gender=Fem|Number=Sing|PronType=Art
storica              storico              ADJ        A          Gender=Fem|Number=Sing
ricetta              ricetto              ADJ        V          Gender=Fem|Number=Sing
per                  per                  ADP        E          
realizzare           realizzare           VERB       V          VerbForm=Inf
degli                di il                ADP        E_RD       Definite=Def|Gender=Masc|Number=Plur|PronType=Art
ottimi               ottimo               ADJ        A          Gender=Masc|Number=Plur
panini               panino               NOUN       S          Gender=Masc|Number=Plur
al                   a il                 ADP        E_RD       Definite=Def|Gender=Masc|Number=Sing|PronType=Art
latte                latte                NOUN       S          Gender=Masc|Number=Sing
.                    .                    PUNCT      FS         
Vi                   vi                   PRON       PC         Clitic=Yes|Number=Plur|Person=2|PronType=Prs
racconterò           racconterò           VERB       V          Mood=Ind|Number=Sing|Person=1|Tense=Fut|VerbForm=Fin
anche                anche                ADV        B          
come                 come                 ADP        E          
mai                  mai                  ADV        B          
dei                  di il                ADP        E_RD       Definite=Def|Gender=Masc|Number=Plur|PronType=Art
=======================
Showing first 30 annotations.
```

## GitHub Repository

The project is publicly available on GitHub. The repository contains the source code, documentation, installation instructions, requirements, sample corpus data, and license information.

[Corpus Linguistics Toolkit](https://github.com/ilaria-valenti/Corpus_Linguistics_Toolkit)

To obtain the project, clone the repository using:

```bash
git clone <https://github.com/ilaria-valenti/Corpus_Linguistics_Toolkit>
cd <Corpus Linguistics Toolkit>
```

After cloning the repository, follow the Installation instructions to create the virtual environment and install the required dependencies.

The repository contains:

- the Python source code;
- the project documentation;
- the `requirements.txt` file;
- the sample corpus and data files;
- the `LICENSE` file;
- the `README.md` with installation and usage instructions.

## Challenges Faced

During the development of the corpus tool, several challenges were encountered, particularly concerning efficiency, organization, and the integration of the different components.

One of the main challenges was managing large outputs produced by corpus searches and analyses. Some searches can return a large number of results, especially when working with a corpus containing more than 100,000 tokens. The output therefore had to be designed so that it remained useful and readable in the terminal.
One of the main challenges was managing large outputs produced by corpus searches and analyses. Some searches can return a large number of results, especially when working with a corpus containing more than 100,000 tokens. The output therefore had to be designed so that it remained useful and readable in the terminal.

Another challenge was optimizing the scraping and processing workflow. Initially, processing the corpus every time the program was started would have been inefficient. To avoid repeating the same operations unnecessarily, the project was designed to save the processed corpus and its associated information in a JSON file. The program can then load the already processed data when it is available, while still providing the option to re-scrape or re-process the corpus when needed.

A further challenge was integrating the different functionalities into a single main program. The project contains several independent components, including scraping, preprocessing, searching, and data analysis. These functionalities had to be organized into separate modules and then connected through the main menu so that they could work together as a single command-line tool.

The project also required several optimization and code organization decisions. For example, helper functions such as get_all_tokens() and get_all_filtered_tokens() were introduced to avoid repeating the same operations in different parts of the program and to make the code easier to reuse.

Finally, some of the implementation required researching Python libraries and specific programming techniques that were not initially familiar. For example, the os module was used to check whether the processed corpus file already exists before deciding whether the data should be loaded or processed again. This helped make the overall workflow more efficient and automated.

## License

### Source Code

The source code of this project is released under the MIT License.

### Corpus and Source Data

The corpus data included in this project was collected from the public website *Catia in Cucina*:

https://blog.giallozafferano.it/catiaincucina/

The original texts and images are the property of their respective author, Catia Rastelli, and are protected by copyright. The source website states that its content is available for personal and non-commercial use, provided that the source is cited and linked.

The corpus is included in this project for academic and educational purposes. The original source URL and license information are preserved in the corpus metadata for each document.

The copyright and usage conditions of the original corpus content remain with the original copyright holder and are not affected by the license of the source code.
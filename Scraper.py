
from bs4 import BeautifulSoup
from urllib.request import urlopen
import json
from nltk.tokenize import word_tokenize


#urls are too many, so they are listed in a txt file
# Each line of the file contains one URL to be scraped.
def load_urls(filename="urls.txt"):
    with open(filename, "r", encoding="utf-8") as file:
        urls = []

        for line in file:
            urls.append(line)
    return urls

    
def scraper():
    urls = load_urls()
    # Create the JSON file that will contain the collected corpus texts and their metadata.
    file =  open("corpus_and_metadata.json", "w", encoding='utf-8')

    data = []
    total_tokens = 0

    for url in urls:
        html = urlopen(url).read()
        soup = BeautifulSoup(html, "html.parser")

        # Get title from h1 element
        title = soup.find('h1').text.strip() # Using text as we only need the single text element. get_text will get all child string and it's not needed here

        #Get the blog title
        blog_title = soup.find('p', {'class': 'site-title'}).find('a').text.strip()

        # Get the author: span with class post-author
        author = soup.find('span', {'class' : 'post-author'}).find('a').text.strip()
       
        # Get the date: span with class post-date
        date_span = soup.find('span', {'class' : 'post-date'})
        # Date is inside time tag
        date_tag = date_span.find('time')
        date_text = date_tag.text.strip()
        date_year = date_tag.get('datetime').split("-")[0] #get the year from the date time attribute 

        #Get the genre: span with recipe value and label (Example: Cucina Italiana / Italian Cuisine)
        genre_tag = soup.find('ul', {'class': 'recipe-info'}).find('li',{'class': 'cuisine'})
        genre_label_span = genre_tag.find('span', {'class': 'recipe-label'})
        genre_value_span = genre_tag.find('span', {'class': 'recipe-value'})
        genre_text = genre_label_span.text.strip() + " " + genre_value_span.text.strip() 

        #Get license
        license_text = soup.find('div', {'id': 'text-3'}).find('div', {'class': 'textwidget'}).find('p').text.strip()

        
        # get text from paragraphs
        text_list = []
        for p in soup.find_all("p"):
            text = p.get_text(" ", strip=True)
            text_list = text_list + [text]

         # Paragraphs are joined with blank lines         
        full_text = "\n\n".join(text_list)

        # Token count for this document
        tokens = word_tokenize(full_text, language="italian")
        nr_tokens = len(tokens)
        total_tokens += nr_tokens

        #metadata to store
        metadata = {
            "blog_title": blog_title,
            "title": title,
            "source": url,
            "author": author,
            "year": date_year, 
            "date": date_text,
            "genre": genre_text,
            "license": license_text,
        }

        #data is a list with all metadata and the full corpus for each url
        data = data + [{
            "metadata": metadata,
            "corpus": full_text
        }]

    print("============================")
    print(f"Total documents: {len(data)}")
    print(f"Total tokens in corpus: {total_tokens}")
    print("============================")

    #Ascii=False to make all italian characters readable
    json.dump(data, file, indent=4, ensure_ascii=False)
    file.close()



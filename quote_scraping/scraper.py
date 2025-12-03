from collections import Counter

import requests 

from bs4 import BeautifulSoup



def scrape_quotes():
    url = "http://quotes.toscrape.com/"

    try:
        response = requests.get(url)
    except requests.exceptions.RequestException as e:
        print(f"Something went wrong: {e}")
        return
    
    if response.status_code != 200:
        print("Unexpected response:")
        print(f"Status code: {response.status_code}")
        print(response.text)
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    quotes_divs = soup.find_all("div", class_="quote")
    print(f"The number of quotes is {len(quotes_divs)}")

    author_smalls = soup.select("div.quote small.author")
    print(author_smalls)

    authors = [author_small.text for author_small in author_smalls]

    print(f"There are {len(set(authors))} unique authors")

    authors_and_occurences = dict(Counter(authors))

    author_with_the_most_quotes = max(authors_and_occurences, key=authors_and_occurences.get)

    print(f"The author with the most quotes is {author_with_the_most_quotes} with {authors_and_occurences[author_with_the_most_quotes]} quotes")

    quote_spans = soup.select("div.quote span.text")
    no_of_quotes_with_is = sum("is" in quote_span.text.lower() for quote_span in quote_spans)
    print(["is" in quote_span.text.lower() for quote_span in quote_spans])
    print(f"The number of quotes with 'is' is {no_of_quotes_with_is}")

    tags_a = soup.select("div.quote div.tags a.tag")

    tags = [tag_a.text for tag_a in tags_a]
    print(tags)

    tags_with_occurences = Counter(tags)
    print(tags_with_occurences)

    for tag, occurence in tags_with_occurences.items():
        print(f"{tag} -> {occurence}")


scrape_quotes()
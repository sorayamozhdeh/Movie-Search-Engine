# Movie Search Engine 🎬

## About the Project

I developed this Movie Search Engine as a programming and information retrieval project approximately three years ago.

One important thing I would like to mention is that **this project was entirely written and developed without using Artificial Intelligence tools.** I worked on the implementation, data processing, text analysis, and search functionality myself.

The main goal of this project was to understand how a search engine works behind the scenes and how information retrieval techniques can be used to find relevant documents based on a user's query.

I chose movies as the subject of this project because movie pages contain different types of textual information, such as titles, introductions, plots, and other metadata. This made them a suitable dataset for experimenting with text processing and information retrieval techniques.

---

## Project Description

This project is a Python-based movie search engine that collects information from movie-related web pages, processes the extracted text, builds an inverted index, and retrieves relevant movies based on user queries.

The project follows several steps, starting with web scraping and ending with displaying search results through a graphical user interface.

I used Python and several libraries to implement the different parts of the system.

## 1. Data Collection and Web Scraping

The first step was collecting movie information.

I used BeautifulSoup and Requests to retrieve web pages and extract movie-related information.

The project uses movie links collected from the provided HTML dataset and retrieves the corresponding Wikipedia pages.

For each movie, I extract information such as:

- Movie title
- Introduction
- Plot summary
- Movie name
- Director
- Producer
- Writer
- Cast
- Music
- Release date
- Running time
- Country
- Language
- Budget

The extracted information is stored in dictionaries and then saved in TSV files for further processing.

## 2. Text Preprocessing

After collecting the data, I needed to prepare the textual information for the search process.

For this part, I used the NLTK library.

The preprocessing steps include:

- Tokenization: Splitting text into individual words.
- Stop-word removal: Removing common English words that are not particularly useful for searching.
- Punctuation removal: Removing unnecessary punctuation marks.
- Lowercase conversion: Converting words to lowercase.
- Stemming: Using the Porter Stemmer algorithm to reduce words to their stems.

For example, words such as:

`playing`, `played`, and `plays`

can be reduced to a common stem.

The purpose of these steps is to reduce unnecessary differences between words and make document matching more effective.

## 3. Inverted Index Construction

One of the main parts of this project is building an inverted index.

Instead of searching through every document from the beginning for every query, I created an index that connects terms to the documents in which they appear.

The project builds two inverted-index structures:

- A dictionary that assigns an identifier to each term.
- A second dictionary that stores the document indexes associated with each term.

This structure helps organize the collected information and provides a foundation for the retrieval process.

The generated index is also saved in JSON format.

## 4. TF-IDF Calculation

I also implemented the TF-IDF technique to calculate the importance of words in documents.

TF-IDF consists of two main components:

**Term Frequency (TF):**

Measures how frequently a term appears in a document relative to the document's total number of words.

**Inverse Document Frequency (IDF):**

Measures how important a term is across the document collection. Words that appear in many documents receive a lower IDF value.

The final TF-IDF score is calculated by multiplying TF by IDF.

I implemented this calculation to explore how term importance can be measured in an information retrieval system.

## 5. Query Processing and Cosine Similarity

After building the indexes and processing the documents, the next step is searching.

When a user enters a query, the system:

1. Converts the query to lowercase.
2. Splits the query into individual words.
3. Searches for documents containing the query terms.
4. Identifies documents that contain all the query words.
5. Calculates cosine similarity between the query and candidate documents.

For cosine similarity, I represent the query and each candidate document using binary word-presence vectors.

The similarity score is calculated using the cosine similarity formula.

This allows the system to measure how closely the document's vocabulary matches the user's query.

## 6. Graphical User Interface

For the graphical interface, I used Tkinter.

The user can enter a search query and click the Search button.

The results are displayed in a table containing:

- Movie Title
- Introduction
- Wikipedia URL
- Cosine Similarity Score

The application displays up to 10 search results, ordered by their similarity scores.

---

## Technologies and Libraries

The main technologies and libraries used in this project are:

- **Python:** Main programming language.
- **NLTK:** Text preprocessing, tokenization, stop-word removal, and stemming.
- **BeautifulSoup:** HTML parsing and information extraction.
- **Requests:** Sending HTTP requests and downloading web pages.
- **Pandas:** Used in the original development environment.
- **PrettyTable:** Displaying tabular search results in the terminal.
- **Tkinter:** Building the graphical user interface.
- **JSON:** Storing inverted-index data.
- **CSV:** Working with intermediate TSV files.

## Project Structure

```text
Movie-Search-Engine/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
└── data/
    ├── raw/
    │   └── articles/
    │
    └── processed/
```

The data directories are created and populated during the execution of the program.

## Installation and Execution

First, clone the repository:

```bash
git clone https://github.com/sorayamozhdeh/Movie-Search-Engine.git
```

Move into the project directory:

```bash
cd Movie-Search-Engine
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

NLTK resources such as `punkt_tab` and `stopwords` are also required.

On Ubuntu, Tkinter can be installed using:

```bash
sudo apt install python3-tk
```

Run the project:

```bash
python3 main.py
```

**Note:** The application requires an internet connection to collect the movie pages. The original implementation also includes a terminal-based query step before opening the graphical interface.

## What I Learned

Working on this project helped me understand several important concepts in Python programming and Information Retrieval.

Some of the most valuable topics I explored were:

- Web scraping and HTML parsing
- Working with structured and unstructured data
- Natural Language Processing fundamentals
- Text preprocessing techniques
- Inverted indexes
- TF-IDF
- Cosine similarity
- Information Retrieval
- Building a graphical application with Tkinter
- Working with JSON and TSV files

## Final Note

This project represents one of my earlier practical experiences with Python and Information Retrieval.

Although it was developed approximately three years ago, it remains an important part of my programming journey because I implemented its different components myself and learned how the individual techniques work together to build a basic search engine.

The project is designed to process up to 30,000 movies. However, I set the processing range to 100 movies in this version to make execution faster and demonstrate the output more easily.

This limit can be changed directly in the code to process the entire dataset of 30,000 movies.

**Developed independently, without AI assistance.**

---

## Author

**Soraya Mozhdeh**

GitHub: https://github.com/sorayamozhdeh

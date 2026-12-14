# Books to Scrape - Web Scraping Project

## Description
This is a beginner-level web scraping project built using Python and BeautifulSoup. The project scrapes book information from [Books to Scrape](https://books.toscrape.com/), a static website designed specifically for practicing web scraping.

The main objective of this project is to apply Python web scraping concepts and understand how to extract useful information from HTML pages using BeautifulSoup.

## Features
- Scrapes book information from all 50 catalogue pages.
- Extracts book titles.
- Extracts book prices.
- Retrieves individual book page links.
- Displays the availability status of books.
- Uses BeautifulSoup to parse and extract HTML elements.

## Technologies Used
- **Python** – Main programming language.
- **Requests** – To send HTTP requests and retrieve webpage content.
- **BeautifulSoup4** – To parse HTML and extract information.
- **lxml** – HTML parser used with BeautifulSoup.

## Project Structure
```text
Books-Web-Scraping/
│
├── main.py
└── README.md
```

## Installation

**1. Clone the repository**
```bash
git clone <your-repository-link>
```

**2. Navigate to the project directory**
```bash
cd Books-Web-Scraping
```

**3. Install the required libraries**
```bash
pip install requests beautifulsoup4 lxml
```

## How to Run

Run the Python file using:

```bash
python main.py
```

The program will automatically visit all 50 catalogue pages and extract the available book information.

## Information Extracted

For every book, the program extracts:

| Field | Description |
|---|---|
| Title | Name of the book |
| Price | Listed price of the book |
| Link | Individual book page URL |
| Availability | Stock status |

## Concepts Practiced
- Sending HTTP requests using the Requests library.
- Parsing HTML using BeautifulSoup.
- Finding HTML elements using `find()` and `find_all()`.
- Extracting text using `.text` and cleaning it using `.strip()`.
- Accessing HTML attributes such as `href`.
- Using functions to organize scraping logic.
- Iterating through multiple web pages.

## Learning Objective
This project is created purely for educational and practice purposes. It focuses on understanding the fundamentals of web scraping and applying BeautifulSoup to extract structured information from static websites.

## Website
[Books to Scrape](https://books.toscrape.com/)

---

**Note:** This is a practice project. It does not store scraped information in a database or export it into a file. The extracted information is currently displayed directly in the terminal.

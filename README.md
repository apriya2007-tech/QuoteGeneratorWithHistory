# Quote Generator with History

## Project Description
A Flask-based web application that fetches random inspirational quotes from the DummyJSON API and stores them in an SQLite database.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- SQLite
- Requests Library
- DummyJSON API

## Features
- Generate random quotes.
- Display quote and author.
- Store quote history in SQLite.
- Display the latest 10 quotes.
- Prevent duplicate quotes.
- Handle API failures with friendly messages.
- Preserve history after application restart.

## Installation and Setup

1. Clone the repository.
2. Open the project folder.
3. Create a virtual environment:

   python -m venv venv

4. Activate the environment:

   Windows:
   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Run the application:

   python app.py

7. Open your browser:

   http://127.0.0.1:5000

## Database
SQLite automatically creates quotes.db when the application starts.

## API Used
https://dummyjson.com/quotes/random

## Screenshot
![Quote Generator Screenshot](screenshots/quote-generator.png)

## Author
Priya
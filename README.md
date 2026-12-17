# mini-programs

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat&logo=c&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat)](LICENSE)

A list of smaller scale programs.

## Setup
```bash
# Create a virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1   # Windows (PowerShell)
source venv/bin/activate      # macOS / Linux

# Install the requirements
pip install -r requirements.txt
```

## Python

• [Academy Analysis](python/academy_analysis.py): Evaluates football academy players. Generates a 25 man Greek U19 squad, scores every player against weights tuned to their position, then groups the squad by playing style with PCA and K-Means. Requires `numpy`, `pandas`, `matplotlib`, `seaborn` and `scikit-learn`.

• [Credit Card Validator](python/credit_card_validator.py): Checks whether a card number is valid using the Luhn algorithm, accepting the 13 to 19 digits used by Visa, Mastercard and Amex.

• [Dice Roll](python/dice_roll.py): Rolls any number of dice and prints the results side by side as ASCII art faces. Needs a UTF-8 terminal.

• [Roman Numerical Converter](python/roman_numerical_conv.py): Converts integers to Roman numerals and back, covering 1 to 3999 and the subtractive pairs such as CM, CD and XC.

• [URL Shortener](python/url_shortener.py): Shortens any link through TinyURL. Requires `pyshorteners`.

• [Weather CMD](python/weather_cmd.py): Prints the current temperature and conditions for a city given as a command line argument. Requires `requests`, `python-dotenv` and a `key.env` holding a `WEATHER_API_KEY` from OpenWeatherMap.

## C

• [Gomoku](c/gomoku.c): Five in a row on a 15x15 board against the computer, played in the terminal. Detects wins across rows, columns and both diagonals, and keeps a running score for the session.

## License
This repository is licensed under the [MIT License](https://github.com/NikolaosGazis/mini-programs?tab=MIT-1-ov-file).

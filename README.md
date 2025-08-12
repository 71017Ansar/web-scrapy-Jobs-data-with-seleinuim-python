# ActuaryList Job Scraper

This project is a simple Python script that uses Selenium to scrape job postings from [actuarylist.com](https://www.actuarylist.com) and saves the extracted data to a JSON file.

## Features
- Opens a Chrome browser using Selenium
- Navigates to the ActuaryList jobs page
- Extracts company name, job title, country, and posting date for each job
- Saves the data to `extracted_jobs.json`

## Requirements
- Python 3.7+
- Google Chrome browser installed
- ChromeDriver (automatically managed by `webdriver_manager`)


### Python Packages
Install the required packages using pip and the provided requirements file:

```bash
pip install -r requirements.txt
```

## How to Run
1. Clone or download this repository to your local machine.
2. Open a terminal and navigate to the `Extract Jobs` directory.
3. Run the script:

```bash
python main.py
```

4. The script will open a browser, extract job data, and save it to `extracted_jobs.json` in the same directory.
5. Press Enter in the terminal to close the browser after extraction is complete.

## Output
- The extracted job data will be saved in `extracted_jobs.json` as a list of objects, each containing:
  - `company`: Company name
  - `job_title`: Job title
  - `country`: Country name
  - `posted_on`: Job posting date

## Notes
- Make sure you have a stable internet connection while running the script.
- If the website structure changes, you may need to update the CSS selectors in `main.py`.

## Troubleshooting
- If you encounter issues with ChromeDriver, ensure your Chrome browser is up to date.
- For any Selenium errors, check the terminal output for details.

## License
This project is for educational and demonstration purposes.

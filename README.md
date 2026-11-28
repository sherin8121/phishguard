# PhishGuard – Smart Phishing & Fake Website Detector

PhishGuard is a beginner-friendly cybersecurity web application that checks a URL for common warning signs and gives an indicative risk score.

## Features
- URL input and basic validation
- Checks for missing HTTPS, IP-based hosts, URL shorteners, unusually long URLs, encoded domains, and suspicious words
- Indicative risk score from 0 to 100
- Lower Risk / Suspicious / High Risk result
- SQLite scan history
- Responsive dashboard

## Technology
- Python
- Flask
- HTML, CSS
- SQLite

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser.

## Important limitation
This is an educational URL-pattern checker, not a commercial anti-phishing service. It does not visit websites, check live reputation feeds, or guarantee that a URL is safe. A low score must not be treated as proof of safety. The current version uses transparent heuristic rules; it does not yet contain a trained machine-learning model.

## Future improvements
- Add a properly sourced and licensed phishing URL dataset
- Train and evaluate a machine-learning classifier
- Add domain age and reputation checks through trusted APIs
- Add automated tests and deployment

## Author
## Author

SHAIK SHERIN BANU

GitHub: https://github.com/sherin8121



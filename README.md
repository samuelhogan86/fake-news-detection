#fake news detection demo setup

Clone the repo

    git clone https://github.com/samuelhogan86/fake-news-detection

We're using a venv

    python -m venv venv

Activate your venv

    .\venv\Scripts\Activate

    Or for Mac users

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Run:

    python ./scripts/test.py

Note: This code fetches your data, too. The data files will be placed in ./data/ if not already present.

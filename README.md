<div align="center">

# CST1510 Earthquake Data App

**A Streamlit app for exploring and managing recent earthquake data from the USGS.**

[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Built with Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

**Demo video:** 

</div>

---

## About

This coursework project lets users register and sign in to explore earthquake records from the U.S. Geological Survey (USGS). The app includes searchable data, charts, record management, and an optional AI assistant that answers questions using a summary of the dataset.

The included dataset is fetched from the [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/query). The fetch script requests up to 500 recent earthquakes with a magnitude of at least 2.5.

## Features

- **Accounts:** register and log in with passwords stored as bcrypt hashes.
- **Data browser:** search records, sort columns, and view the full dataset.
- **Dashboard:** filter by category and explore summary metrics and charts.
- **Record management:** add, edit, and delete earthquake records.
- **Ask AI:** ask questions about the dataset using the Groq API (requires an API key).
- **SQLite storage:** stores user accounts and the records table locally.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11+ |
| Web app | Streamlit |
| Database | SQLite |
| Data handling | pandas, requests |
| Password hashing | bcrypt |
| AI client | OpenAI Python client with the Groq API |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/jagng001316-source/CST1510_CW2..git
cd CST1510_CW2.
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python load_data.py
streamlit run main.py
```

On Windows, create the environment with `py -m venv .venv` and activate it with `.venv\Scripts\activate`.

The repository includes `DATA/raw.csv`, so you can load the bundled data without fetching it again. To download a fresh dataset from the USGS and reload the database, run:

```bash
python fetch_data.py
python load_data.py
```

Loading the CSV replaces the current records table, including any edits made through the app.

## AI Configuration

The Ask AI page uses Groq by default and needs an API key. Create `.streamlit/secrets.toml` from the example file:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Add your key to `.streamlit/secrets.toml`:

```toml
AI_API_KEY = "your-groq-api-key"
```

You can also provide the key through the `AI_API_KEY` environment variable. **Never commit your real key.** The actual secrets file is excluded by `.gitignore`.

## Usage

1. Open the app and register an account, then log in.
2. Use **Data** to search and sort earthquake records.
3. Use **Dashboard** to filter and chart the data.
4. Use **Manage** to add, edit, or delete records.
5. Use **Ask AI** to ask questions about the dataset (requires an API key).

## Project Structure

```text
CST1510_CW2/
├── main.py                  # Login, registration, and home page
├── pages/
│   ├── 1_Data.py            # Searchable earthquake data
│   ├── 2_Dashboard.py       # Filters, metrics, and charts
│   ├── 3_Manage.py          # Add, edit, and delete records
│   └── 4_Ask_AI.py          # AI assistant for the dataset
├── app_model/
│   ├── ai.py                # AI client and dataset summary
│   ├── db.py                # SQLite connection
│   ├── records.py           # Record queries and CRUD functions
│   ├── schema.py            # User table definition
│   ├── session.py           # Login session helpers
│   └── users.py             # Registration, login, and password hashing
├── DATA/
│   └── raw.csv              # Source data used to initialize the database
├── tests/
│   └── test_project.py      # Automated tests
├── fetch_data.py            # Downloads earthquake data from USGS
├── load_data.py             # Loads CSV data into SQLite
└── requirements.txt
```

The SQLite database is created locally at `DATA/app.db` and is not included in Git. Run `python load_data.py` to initialize it.

## Security

- Passwords are hashed with bcrypt; plaintext passwords are not stored.
- SQL query values use placeholders, and column names are checked against the database schema.
- API keys belong in `.streamlit/secrets.toml` or the `AI_API_KEY` environment variable, not in source files.
- The local database and secrets file are excluded from Git.

## Tests

Run the test suite with:

```bash
python -m pytest
```

## Deployment

To deploy with [Streamlit Community Cloud](https://share.streamlit.io/), connect the GitHub repository and select `main.py` as the app entry point. Add `AI_API_KEY` under the app's secrets settings to enable Ask AI.

The app uses a local SQLite database. For deployment that must retain user accounts and data changes across restarts or redeployments, configure persistent database storage.

## Author

**Gibril** · [GitHub](https://github.com/jagng001316-source)

Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Earthquake data:** [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/query)
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [pandas](https://pandas.pydata.org/), [requests](https://requests.readthedocs.io/), [bcrypt](https://pypi.org/project/bcrypt/), and [OpenAI Python](https://github.com/openai/openai-python)
- **Generative AI:** used to help draft and edit this README.

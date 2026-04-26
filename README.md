# Currency Charts App (NBP API)

A desktop application written in Python that visualizes currency exchange rates and gold prices using data from the National Bank of Poland (NBP API).

<img width="1920" height="1032" alt="2026-04-26_20h55_10" src="https://github.com/user-attachments/assets/704f562c-0e2e-4a76-93e7-8700408247f5" />

## Features

* Fetches real historical data from NBP API
* Supports multiple assets:

  * Currencies: USD, EUR, GBP, JPY, CNY, CAD, AUD, CHF, NOK, SEK, CZK, HUF
  * Gold (PLN per gram)
* Multi-selection (compare multiple assets on one chart)
* Time range selection:

  * 30 days
  * 90 days
  * 180 days
* Embedded chart (Matplotlib inside Tkinter UI)
* Interactive hover:

  * shows date and value
* Statistics for each asset:

  * Minimum value + date
  * Maximum value + date
  * Average value
* Export chart to PNG

## Technologies

* Python 3.x
* Tkinter (GUI)
* Matplotlib (charts)
* Requests (API communication)

## Project Structure

```
currency-app/
│
├── domain/            # business logic
├── application/       # use cases
├── infrastructure/    # API client
├── presentation/      # UI and charts
├── main.py
```

## Installation

```bash
git clone https://github.com/MarcinLu/currency-app
cd currency-app
pip install -r requirements.txt
```

## Running the app

```bash
python main.py
```

## NBP API

Data is fetched from the official NBP API:

* Exchange rates:
  https://api.nbp.pl/api/exchangerates/rates/a/{code}/last/225/
* Gold prices:
  https://api.nbp.pl/api/cenyzlota/last/225/

Notes:

* Maximum range: 225 days
* No data for weekends and holidays

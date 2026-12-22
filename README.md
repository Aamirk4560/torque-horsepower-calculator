# ⚙️ Torque and Horsepower Calculator

A Streamlit app that calculates horsepower from torque, or torque from horsepower, at a given engine speed.

## Features

- Works in both directions
- Plots how the result changes with engine speed

## How it works

`HP = torque (ft-lb) × RPM / 5252`. The constant comes from the definition of one horsepower as 33,000 ft-lb per minute, divided by 2π.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/torque-horsepower-calculator.git
cd torque-horsepower-calculator
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface and chart |
| `calculator.py` | Formulas |
| `test_calculator.py` | Tests |

## Tests

```bash
pip install pytest
python -m pytest
```

## License

MIT. See [LICENSE](LICENSE).

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))

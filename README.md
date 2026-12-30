# Student Performance Dashboard

Python Streamlit project for Project 9, Group 9. It generates 200 reproducible synthetic
students, validates uploaded CSV files, predicts final scores, and demonstrates all ten
linear-algebra modules.

## Run

```powershell
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Open the local URL shown by Streamlit. Use the sidebar to switch pages.

## Simplest design choice

The project deliberately uses one pandas DataFrame in Streamlit session state, short
functions, Plotly charts and no database, login or web framework. Synthetic data is fixed
with NumPy seed 42. The mental-health result is an illustrative score, not a diagnosis.

## Validation

```powershell
py -m pytest -q
py make_docs.py
```

The CSV upload must contain all academic columns listed in `data.py`. Dashboard-only
columns are optional; their charts are hidden when absent. Required values are numeric,
within configured ranges, unique by `student_id`, and at least ten rows. Constant modelling
columns are rejected.

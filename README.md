# Python Learn

My practice projects from learning Python, mostly following the
*Python Mega Course* on Udemy. Each folder is a separate project, roughly
in the order I built them.

## Projects

| Folder | What it is |
| --- | --- |
| [`py1_basic`](py1_basic) | First steps: a hello-world script. |
| [`py2_task_manager`](py2_task_manager) | A to-do list app for the command line that saves tasks to a text file, plus practice with loops and a GUI version in progress. |
| [`report_robot`](report_robot) | Reads sales spreadsheets, builds a PDF report with a chart, and emails it. |
| [`weather_api`](weather_api) | A Flask web API that serves historical temperature data by station, date and year. |
| [`weather_forecast`](weather_forecast) | A Streamlit web app that shows a 5-day forecast (temperature chart or sky pictures) for any city, using the OpenWeather API. |
| [`book_analyzer`](book_analyzer) | Jupyter notebooks that analyze a book's text: regex search, most common words, and sentiment per chapter with NLTK. |

## Running a project

You need Python 3. Each project runs on its own from inside its folder:

```
cd weather_api
python main.py
```

Install a project's libraries before you run it. For example, `weather_api`
needs `pip install flask pandas`. `report_robot` lists its libraries in
`pyproject.toml`; install them with `uv sync`.

Some projects need files that aren't in the repo:

- `weather_api` needs the weather dataset in `weather_api/data_small/`.
- `report_robot` needs a `.env` file with the email account to send from.
- `weather_forecast` needs a free OpenWeather API key in `weather_forecast/.env`
  (copy `.env.example`). Start it with `streamlit run main.py`.

## Status

This is a learning repo, so the code is meant for practice, not production,
and some projects are unfinished.

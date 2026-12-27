# My Expenses

A small expense tracker, built with AI for the **DevSecOps for Beginners** video series.

> **Warning: this app has security problems on purpose.**
> We find and fix them in the next lessons. Run it only on your own computer.
> Don't put it online, and don't type real personal information into it.

## Run it with Docker

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and open it.
2. Open a terminal in this folder.
3. Pack the app into a box (an *image*):

   ```
   docker build -t expense-tracker .
   ```

4. Start the box (a *container*):

   ```
   docker run -p 127.0.0.1:8000:8000 expense-tracker
   ```

5. Open <http://localhost:8000> in your browser.

Press `Ctrl+C` in the terminal to stop it.

Each new container starts with fresh sample data. To keep your data, use this command instead:

```
docker run -p 127.0.0.1:8000:8000 -v expense-data:/data expense-tracker
```

## Run the tests

You need Python 3.13.

```
pip install -r requirements.txt pytest
python -m pytest
```

## What's in the folder

| File | What it does |
|---|---|
| `app.py` | The app itself |
| `templates/index.html` | The web page |
| `static/style.css` | Colours and layout |
| `requirements.txt` | The packages the app needs |
| `tests/test_app.py` | Code that checks our code |
| `Dockerfile` | The recipe for packing the app |
| `.dockerignore` | What to leave out of the box |
| `PROMPT.md` | The request to give an AI |

## Your challenge

The app says one private expense is hidden. But one strange line typed into the search box reveals it.

Can you find the line in `app.py` that lets this happen? Leave the line number in the video comments.

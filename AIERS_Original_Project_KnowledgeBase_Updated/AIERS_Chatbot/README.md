# AIERS Chatbot Website

A responsive college-enquiry chatbot website built with Flask, HTML, CSS and JavaScript. The original website UI and styling are retained. The college FAQ knowledge base is stored in `college.db` (SQLite).

## Requirements
- Python 3.9 or newer
- Internet connection for the optional Google Fonts stylesheet

## Run locally in VS Code (Windows)
1. Extract the ZIP file.
2. Open the `AIERS_Chatbot` folder in VS Code.
3. Open Terminal → New Terminal.
4. Install dependencies: `py -m pip install -r requirements.txt`
5. Update/populate the knowledge base: `py update_database.py`
6. Start the chatbot: `py app.py`
7. Open `http://127.0.0.1:5000` in your browser.

If the `py` command is unavailable, use `python` instead. Keep the terminal open while using the chatbot. Press Ctrl+C to stop the server.

## Updating the knowledge base
Edit `college_data` in `update_database.py`, then run `py update_database.py` again. Existing matching questions are updated and new questions are inserted. A backup is created before modifying a database that already contains entries.

## Important
This is a keyword-matching FAQ chatbot, not a generative AI model. Confirm changing fees, dates, eligibility and policies with the official college office before publishing.

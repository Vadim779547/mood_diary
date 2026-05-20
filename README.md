Mood Diary Bot
Description

Mood Diary Bot is a Telegram chatbot developed using Python.
The purpose of the project is to help users save and manage their mood records.
The bot allows users to:

save mood entries
add comments to mood records
view mood history
view the latest saved record
edit comments
delete records
search records by keywords
receive motivational quotes
work with external APIs

Project Goal
The goal of the project is to create a Telegram chatbot with a user-friendly interface and implement interaction logic using Python.

Technologies Used
Python
Aiogram
SQLite
Requests
Django
Telegram Bot API
OOP principles

Features
Main functions
/start — start the bot
Save mood records
Add comments
/history — display mood history
/last — show the last record
/search — search records by keyword
/delete_last — delete the last record
/edit_last — edit the last comment
/api_demo — API demonstration
Random motivational quote

OOP Implementation

The project uses Object-Oriented Programming concepts:

Inheritance

MoodEntry inherits from BaseEntry

Encapsulation

Private field:

__comment

with:

property
setter
Polymorphism

Method:

get_info()

is overridden in the child class.

Database

SQLite database is used for storing information.

Stored information:

User ID
Mood
Comment
Date and time

Database file:

moods.db

Project Structure
mood_diary/
│
├── main.py
├── database.py
├── buttons.py
├── config.py
├── models.py
├── moods.db
│
├── moodsite/
│ ├── moods/
│ ├── settings.py
│ ├── urls.py
│
└── README.md

Installation

Install required libraries:

pip install -r requirements.txt
Running the Project

Run the bot:

python main.py
Example Usage

Example:

User: /start

Bot:
Hello, this is Mood Diary Bot.
Press the button to save your mood.

User:
Chooses mood → good

Bot:
Would you like to add a comment?

User:
Today was a productive day.

Bot:
Mood and comment saved successfully.

## Screenshots

### Start menu
![Start](screenshots/start.png)

### Mood selection
![Mood](screenshots/mood_selection.png)

### History
![History](screenshots/history.png)

### API functionality
![API](screenshots/api_demo.png)
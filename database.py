import sqlite3
import requests
import time
Database = "moods.db"
def init_db():
    conn = sqlite3.connect(Database)
    cursor = conn.cursor()
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS moods(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        USER_ID INTEGER NOT NULL,
        MOOD TEXT NOT NULL,
        COMMENT TEXT,
        CREATED_AT TEXT NOT NULL);
    '''
    )
    conn.commit()
    conn.close()
def save_mood(user_id, mood, comment, created_at):
    conn = sqlite3.connect(Database)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO moods(USER_ID, MOOD, COMMENT, CREATED_AT) VALUES (?, ?, ?, ?)",
        (user_id, mood, comment, created_at)
    )
    conn.commit()
    conn.close()
def get_history(user_id):
    conn = sqlite3.connect(Database)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT mood, comment, created_at FROM moods WHERE USER_ID = ? "
        "ORDER BY created_at DESC LIMIT 5",
        (user_id,)
    )
    rows = cursor.fetchall()
    result = []
    if not rows:
        conn.close()
        return None
    else:
        for row in rows:
            one_row = {"mood": row[0],
                       "comment": row[1],
                       "created_at": row[2]}
            result.append(one_row)
    conn.close()
    return result
def format_history(history):
    result = []
    for row in history:
        mood = row["mood"]
        if row["comment"] is None:
            comment = "Без комментариев"
        else:
            comment = row["comment"]
        created_at =  row["created_at"]
        block = (f"Mood: {mood}\n"
                 f"Comment: {comment}\n"
                 f"Created at: {created_at}\n")
        result.append(block)
    return result
def get_quote():
    try:
        url = "https://zenquotes.io/api/random"
        time.sleep(1)
        response = requests.get(url, timeout=5)
        data = response.json()
        if isinstance(data, list):
            data = data[0]
        text = data["q"]
        author = data["a"]
        return f"{text} - {author}"
    except Exception:
        return "Не сдавайся даже плохой день это опыт"
def get_posts_demo():
    try:
        url = "https://jsonplaceholder.typicode.com/posts"
        responce = requests.get(url)
        data = responce.json()
        result = []
        if isinstance(data, list):
            data = data[:5]
            for post in data:
                post_id = post["id"]
                post_title = post["title"]
                post_block = f"ID: {post_id} | Title: {post_title}"
                result.append(post_block)
        return "\n".join(result)
    except Exception:
        return "Не удалось получить данные с api"
def get_last_mood(user_id):
    conn = sqlite3.connect(Database)
    cursor = conn.cursor()
    cursor.execute("SELECT mood, comment, created_at FROM moods WHERE user_id = ?"
                   "ORDER BY created_at DESC LIMIT 1",(user_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return None
    else:
        result = {
            "mood":row[0],
            "comment":row[1],
            "created_at":row[2]
        }
    conn.close()
    return result
def format_last_mood(last_mood):
    mood = last_mood["mood"]
    if last_mood["comment"] is None:
        comment = "без комментариев"
    else:
        comment = last_mood["comment"]
    created_at = last_mood["created_at"]
    result = (f"Mood: {mood}\n"
              f"Comment: {comment}\n"
              f"Created at: {created_at}\n")
    return result
def delete_last_mood(user_id, created_at):
    conn = sqlite3.connect(Database)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM moods WHERE user_id = ? AND created_at = ?", (user_id, created_at))
    conn.commit()
    conn.close()
def update_last_comment(new_comment, user_id, created_at):
    conn = sqlite3.connect(Database)
    cursor = conn.cursor()
    cursor.execute("UPDATE moods SET comment = ? WHERE user_id = ? AND created_at = ?",(new_comment, user_id, created_at))
    conn.commit()
    conn.close()
print(get_quote())
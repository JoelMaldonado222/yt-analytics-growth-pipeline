import sqlite3
from datetime import datetime
from googleapiclient.discovery import build

# Verified Key for the YouTubeTracker Project
API_KEY = "AIzaSyDgcrmZQTOsSqn_RS0eE8n7VgSCkHl8zkE"

# Your specific video IDs
VIDEO_IDS = ["phsFtOeUmEk", "1Sk8PX1nk1o", "sqC6j_NN_9Y"]

def get_stats(video_ids):
    youtube = build("youtube", "v3", developerKey=API_KEY)
    request = youtube.videos().list(part="statistics,snippet", id=",".join(video_ids))
    return request.execute().get("items", [])

def save_to_db(data):
    conn = sqlite3.connect("youtube_data.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS stats (video_id TEXT, title TEXT, views INTEGER, likes INTEGER, comments INTEGER, timestamp TEXT)")
    for item in data:
        cursor.execute("INSERT INTO stats VALUES (?, ?, ?, ?, ?, ?)", (item["id"], item["snippet"]["title"], int(item["statistics"].get("viewCount", 0)), int(item["statistics"].get("likeCount", 0)), int(item["statistics"].get("commentCount", 0)), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    try:
        print("Connecting to YouTubeTracker...")
        video_data = get_stats(VIDEO_IDS)
        save_to_db(video_data)
        print(f"Success! Data for {len(video_data)} videos saved to youtube_data.db")
    except Exception as e:
        print(f"Error: {e}")
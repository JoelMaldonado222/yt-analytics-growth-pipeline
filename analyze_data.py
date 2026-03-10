import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def analyze_and_visualize():
    # 1. Connect and Load Data
    conn = sqlite3.connect("youtube_data.db")
    df = pd.read_sql_query("SELECT * FROM stats", conn)
    conn.close()

    # 2. Clean Data
    df['views'] = pd.to_numeric(df['views'])
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # 3. Calculate Growth
    # Comparison A: 14-Day Velocity (What we watched)
    growth = df.groupby('title').agg({'views': ['first', 'last']})
    growth.columns = ['Start_Views', 'Current_Views']
    growth['Velocity_Growth'] = growth['Current_Views'] - growth['Start_Views']
    
    # Comparison B: Total Lifetime Views (The "Big Picture")
    # This treats the 0-view mark as the start to show total success
    growth['Lifetime_Total'] = growth['Current_Views']

    # 4. Generate the Visualization
    print("\n--- Generating Lifetime Growth Chart ---")
    growth['Lifetime_Total'].plot(kind='bar', color='coral', figsize=(10, 6))
    plt.title('Total Lifetime Views per Drawing Tutorial')
    plt.ylabel('Total Views')
    plt.xlabel('Video Title')
    plt.xticks(rotation=15, ha='right')
    plt.tight_layout()
    
    # 5. Save the image
    plt.savefig('lifetime_growth.png')
    print("Success! 'lifetime_growth.png' has been saved.")
    
    print("\n--- Project Stats ---")
    print(growth[['Velocity_Growth', 'Lifetime_Total']].sort_values(by='Lifetime_Total', ascending=False))

if __name__ == "__main__":
    try:
        analyze_and_visualize()
    except Exception as e:
        print(f"Error: {e}")
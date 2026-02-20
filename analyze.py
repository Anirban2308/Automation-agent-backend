import sqlite3

conn = sqlite3.connect("content.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT platform, AVG(engagement_score)
    FROM content
    GROUP BY platform
""")

results = cursor.fetchall()

for row in results:
    print(f"{row[0]} average engagement: {row[1]:.2f}")

conn.close()
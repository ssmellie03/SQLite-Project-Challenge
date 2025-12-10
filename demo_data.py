import sqlite3

conn = sqlite3.connect("demo_data.sqlite3")
cur = conn.cursor()

cur.executescript("""
CREATE TABLE IF NOT EXISTS demo (
    s TEXT,
    x INTEGER,
    y INTEGER
)
""")

cur.execute("INSERT INTO demo VALUES ('g', 3, 9)")
cur.execute("INSERT INTO demo VALUES ('v', 5, 7)")
cur.execute("INSERT INTO demo VALUES ('f', 8, 7)")

cur.execute("SELECT COUNT(*) FROM demo")
row_count = cur.fetchall()

cur.execute("SELECT COUNT(*) FROM demo WHERE x >= 5 AND y >= 5")
xy_at_least_5 = cur.fetchall()

cur.execute("SELECT COUNT(DISTINCT y) FROM demo")
unique_y = cur.fetchall()

conn.close()


if __name__ == "__main__":
    print("row_count:", row_count)
    print("xy_at_least_5:", xy_at_least_5)
    print("unique_y:", unique_y)

    
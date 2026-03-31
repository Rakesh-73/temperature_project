import psycopg2

conn = psycopg2.connect(
    dbname="tempdb",
    user="postgres",
    password="rakeshriyasaa",
    host="localhost"
)
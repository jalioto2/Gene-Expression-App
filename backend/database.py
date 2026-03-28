import json
#used sqlite3 since it works with SQLite databases
import sqlite3
import pandas as pd

db_name = "bioinformatics.db"
#maybe have to do "database/genes.json"
json_name = "database/genes.json"

#Creates the database and table if they don't exist.
#I know you can create in terminal but decided to code instead
def init_db():

    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    #use triple quotes since this is a long string and can break up
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS genes(
            gene_name TEXT NOT NULL,
            expression REAL NOT NULL,
            condition TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

#Reads the JSON file and inserts data into the SQL table if empty
def seed_data():
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    #check if that data is already in table by seeing how many rows exist in database
    cursor.execute('SELECT COUNT(*) FROM genes')
    if cursor.fetchone()[0] == 0:
        with open(json_name, 'r') as f:
            genes = json.load(f)
            for g in genes:
                cursor.execute(
                    'INSERT INTO genes (gene_name, expression, condition) VALUES (?, ?, ?)',
                    (g['gene'], g['expression'], g['condition'])
                )
        conn.commit()
    conn.close()


#fetches genes, optionally filtered by a minimum expression level.
def get_all_genes(min_expr=None, condition=None):
    conn = sqlite3.connect(db_name)
    # This allows us to access columns by name like a dictionary
    # Did this instead of doing row[2] to get expression level
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()

    query = "SELECT * FROM genes WHERE 1=1" 
    params = []
    
    if min_expr is not None: 
        query += " AND expression >= ?" 
        params.append(min_expr) 

    if condition: 
        query += " AND condition = ?" 
        params.append(condition)

    query += " ORDER BY expression DESC" 
    cursor.execute(query, params) 
    rows = cursor.fetchall() 
    conn.close()

    return [dict(row) for row in rows]


#Calculates the average expression level using SQL.
def get_stats():
    conn = sqlite3.connect(db_name)
    df = pd.read_sql_query("SELECT * FROM genes", conn)

    avg = df["expression"].mean()
    max_gene = df.loc[df["expression"].idxmax()]["gene_name"]

    conn.close()

    return {
        "avg_expression": avg,
        "top_gene": max_gene
    }

#Gets gene with highest expression value
def get_top_gene():
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM genes ORDER BY expression DESC LIMIT 1')
    row = cursor.fetchone()
    conn.close()

    return dict(row) if row else {}
    

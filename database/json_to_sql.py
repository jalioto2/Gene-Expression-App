import json
from sqlalchemy import create_engine, Table, Column, MetaData, Integer, String, Float, JSON, insert

#im aware that I have a different function in database.py called seed_data, which has the same function but wanted to explore SQL more
def insert_genes_to_sql(json_data_string, db_url):
    data = json.loads(json_data_string)
    
    engine = create_engine(db_url)
    metadata = MetaData()

    genes_table = Table(
        'genes', metadata,
        Column('gene_name', String(15), nullable=False),
        Column('expression', Float),
        Column('condition', String(6), nullable=False)
    )

    formatted_data = [
        {
            "gene_name": item["gene"],
            "expression": item["expression"],
            "condition": item["condition"]
        } 
        for item in data
    ]

    with engine.begin() as connection:
        query = genes_table.insert()
        connection.execute(query, formatted_data)
    
    print(f"Successfully inserted {len(formatted_data)} gene records.")
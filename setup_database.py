import pandas as pd
import sqlite3
import os

os.makedirs('database', exist_ok=True)

# establishing database connection
conn = sqlite3.connect('database/olist.db')


datasets = {
    'customers': 'data/olist_customers_dataset.csv',
    'orders': 'data/olist_orders_dataset.csv',
    'order_items': 'data/olist_order_items_dataset.csv',
    'payments': 'data/olist_order_payments_dataset.csv',
    'products': 'data/olist_products_dataset.csv'
}

for table_name, file_path in datasets.items():
    # Load the dataset into a pandas DataFrame
    df = pd.read_csv(file_path)
    
    # Import the DataFrame into the SQLite database
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    
    print(f"{table_name} data has been successfully imported into the SQLite database.")
    print(f"{table_name}: {df.shape[0]:,} records successfully imported.")


#close the database connection
conn.close()

print("Customers data has been successfully imported into the SQLite database.")

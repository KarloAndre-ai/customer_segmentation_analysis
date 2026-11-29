import pandas as pd
import sqlite3

# establishing database connection
conn = sqlite3.connect('database/olist.db')

#load customers dataset
customers = pd.read_csv('data/olist_customers_dataset.csv')

#import customers data into SQLites database
customers.to_sql('customers', conn, if_exists='replace', index=False)

#close the database connection
conn.close()

print("Customers data has been successfully imported into the SQLite database.")
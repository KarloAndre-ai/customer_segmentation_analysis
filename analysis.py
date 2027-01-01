import pandas as pd
import sqlite3

#establishing database connection
conn = sqlite3.connect('database/olist.db')

#question 1: how many records exist in each table?

tables = ['customers', 'orders', 'order_items', 'payments', 'products']

for table in tables:
    query = f"SELECT COUNT(*) AS total_records FROM {table};"
    result = pd.read_sql_query(query, conn)
    print(f"{table}: \n {result}")



print("\n")
print("\n")
#question 2: are there missing values or duplicate records?

for table in tables:
    query_missing = f"""
    PRAGMA table_info({table});
    """
    result_missing = pd.read_sql_query(query_missing, conn)
    columns = result_missing['name']

    for name in columns:
        query_missing_values = f"""
        SELECT COUNT(*) - COUNT({name}) AS missing_values
        FROM {table};
        """
        missing_result = pd.read_sql_query(query_missing_values, conn)
        print(f"{table} - {name}: Missing Values: {missing_result.iloc[0, 0]}")


print("\n")
print("\n")

#question 3: what is the date range of the dataset? 
query_data_range = """
    SELECT MIN(order_purchase_timestamp) AS first_order_date,
    MAX(order_purchase_timestamp) AS last_order_date
    FROM orders;
"""

date_query = pd.read_sql_query(query_data_range, conn)
print(date_query)
print("\n")



#question 4: how many unique customers and orders exist?
query_unique_customers = """
    SELECT COUNT(DISTINCT customer_unique_id) AS unique_customers
    FROM customers;
"""
query_uc = pd.read_sql(query_unique_customers, conn)
print(query_uc)
print("\n")

query_unique_orders = """
    SELECT COUNT(DISTINCT order_id) AS unique_orders
    FROM orders;
"""
query_uo = pd.read_sql(query_unique_orders, conn)
print(query_uo)
print("\n")


#question 5: what percentage of orders were successfully delivered?
query_successful_deliveries =  """
    SELECT COUNT(CASE WHEN order_status = 'delivered' THEN 1 END) * 100.0 / COUNT(*) AS percentage_delivered
    FROM orders;
"""

query_pd = pd.read_sql(query_successful_deliveries, conn)
print(query_pd)
print("\n")


#question 6: what is the total payment value of delivered orders?

query_total_payment_value = """
    SELECT SUM(payment_value) AS total_payment_value
    FROM payments
    INNER JOIN orders
    ON orders.order_id = payments.order_id
    WHERE orders.order_status = 'delivered';
    """

query_tp = pd.read_sql(query_total_payment_value, conn)
print(query_tp)
print("\n")

#question 7: what is the average order value?
query_average_order_value = """
    SELECT SUM(payment_value) / COUNT(DISTINCT orders.order_id) AS average_order_value
    FROM payments
    INNER JOIN orders
    ON orders.order_id = payments.order_id
    WHERE orders.order_status = 'delivered';

"""

query_aov = pd.read_sql(query_average_order_value, conn)
print(query_aov)
print("\n")

#question 8:who are the top 10 customers by spending?

query_top_customers = """
    SELECT customers.customer_unique_id, SUM(payments.payment_value) AS total_spending
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    INNER JOIN payments
    ON orders.order_id = payments.order_id
    WHERE orders.order_status = 'delivered'
    GROUP BY customers.customer_unique_id
    ORDER BY total_spending DESC
    LIMIT 10;

"""
query_ts = pd.read_sql(query_top_customers, conn)
print(query_ts)

#question 9: which states have the highest customer spending?

query_state_spending = """
    SELECT customers.customer_state, SUM(payments.payment_value) AS total_state_spending
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    INNER JOIN payments
    ON orders.order_id = payments.order_id
    WHERE orders.order_status = 'delivered'
    GROUP BY customers.customer_state
    ORDER BY total_state_spending DESC
    LIMIT 10 
"""

query_ss = pd.read_sql(query_state_spending, conn)
print(query_ss)

# Question 10: What percentage of customers are repeat customers?

query_repeat_customers = """
    SELECT customers.customer_unique_id,
           COUNT(DISTINCT orders.order_id) AS total_orders
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    WHERE orders.order_status = 'delivered'
    GROUP BY customers.customer_unique_id
    HAVING total_orders > 1;
"""

query_total_customers = """
    SELECT COUNT(DISTINCT customer_unique_id) AS total_customers
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    WHERE orders.order_status = 'delivered';
"""


# Calculate total customers
query_tc = pd.read_sql(query_total_customers, conn)
total_customer_count = query_tc['total_customers'].iloc[0]
print("Total customers:", total_customer_count)

# Calculate repeat customers
query_rc = pd.read_sql(query_repeat_customers, conn)
repeat_customers_count = query_rc.shape[0]
print("Repeat customers:", repeat_customers_count)

# Calculate repeat customer percentage
repeat_customer_percentage = (repeat_customers_count / total_customer_count) * 100
print(f"Percentage of repeat customers: {repeat_customer_percentage:.2f}%")

#question 11: what is the average number of orders per customer?
query_avg_opc = """
    SELECT COUNT(DISTINCT orders.order_id) * 1.0 / COUNT(DISTINCT customers.customer_unique_id) AS avg_order_per_customer
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    WHERE orders.order_status = 'delivered';

"""

query_aopc = pd.read_sql(query_avg_opc, conn)
print("Average number of orders per customer:", query_aopc)

#question 12: which payment methods are most frequently used?

query_payment_methods = """
    SELECT payment_type, COUNT(*) AS total_payments
    FROM payments
    INNER JOIN orders
    ON orders.order_id = payments.order_id
    WHERE orders.order_status = 'delivered'
    GROUP BY payment_type
    ORDER BY total_payments DESC;
    """
query_pm = pd.read_sql(query_payment_methods, conn)
print(query_pm)

# Question 13: How recently has each customer purchased?
query_freq_purch = """
    SELECT customers.customer_unique_id,
           MAX(orders.order_purchase_timestamp) AS last_purchase_date
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    WHERE orders.order_status = 'delivered'
    GROUP BY customers.customer_unique_id;
"""

query_fp = pd.read_sql(query_freq_purch, conn)


query_fp['last_purchase_date'] = pd.to_datetime(query_fp['last_purchase_date'])


reference_date = pd.to_datetime('2018-10-18')


query_fp['Recency'] = (
    reference_date - query_fp['last_purchase_date'].dt.normalize()
).dt.days

print(query_fp)


#question 14: how frequesntly does each customer purchase?
query_frequency = """
    SELECT customers.customer_unique_id, COUNT( DISTINCT orders.order_id) AS purchase_frequency
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    WHERE orders.order_status = 'delivered'
    GROUP BY customers.customer_unique_id;    
    """
query_f = pd.read_sql(query_frequency, conn)
print(query_f)

#question 15: how much has each customer spent?

query_customer_spending = """
    SELECT customers.customer_unique_id, SUM(payments.payment_value) AS total_spent
    FROM customers
    INNER JOIN orders
    ON customers.customer_id = orders.customer_id
    INNER JOIN payments
    ON orders.order_id = payments.order_id
    WHERE orders.order_status = 'delivered'
    GROUP BY customers.customer_unique_id
    ORDER BY total_spent DESC;
    """

query_cs = pd.read_sql(query_customer_spending, conn)
print(query_cs)


conn.close()

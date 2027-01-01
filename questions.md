1.
How many records exist in each table?
The customers and orders tables each contain 99,441 records, while order_items contains 112,650 records, payments contains 103,886 records, and products contains 32,951 records.

The higher number of order items and payment records compared to orders suggests that individual orders may contain multiple products or payment transactions. However, record counts alone are insufficient to determine whether data is missing or duplicated. Further data validation is necessary to confirm the integrity of the dataset.

2.
Are there missing values or duplicate records?
Searching each dataset within orders, with the largest of missing values across the 5 datasets of 4,908. order_delivered_carrier_date was 1,783. order_delivered_customer_date of 2,965 and lastly with order_approved_at at 160. the next with missing value was products dataset with 610  across product_ categoryname, name, description_length, and photos_qty. 2 missing values across product_weight_g, length_cm, height_cm, width_cm. All to say, these miss_values cannot yet be determined that are actually missing values. For example, orders approved at could have been approved at the same location for multiple orders at once. Further analysis will elighten if they are truly missing values. 

3.
What is the date range of the dataset?
Search, was checked and the earliest orders shipped is 09/04/2016 and the last order was 10/17/2018. This information shows this dataset is 2 years worth of data.
4.
How many unique customers and orders exist?
dataset shows that 99,441 was the original amount but unique_customers is lower because some of those returning customers purchased multiple times to lower the amount down to 96,096.

5.
What percentage of orders were successfully delivered?
97.020344% were successful.

6.
What is the total payment value of delivered orders?
The total payment is R$15,422,461.77.
7.
What is the average order value?

The average order value is R$159.86. This allows us to create a baseline with future information to see if opporunities are available for the company to increase revenue through other products or at the very least increasing pricing to increase AOV. 
8.
Who are the top 10 customers by spending?
The top 10 customers spending are in descending order starting with 0a0a92112bd4c708ca5fde585afaa872 at R$13,664.08, da122df9eeddfedc1dc1f5349a1a690c at R$7,571.63, 763c8b1c9c68a0229c42c9fc6f662b93 at R$7,274.88, dc4802a71eae9be1dd28f5d788ceb526 at R$6,929.31, 459bef486812aa25204be022145caa62 at R$6,922.21, ff4159b92c40ebe40454e3e6a7c35ed6 at R$6,726.66, 4007669dec559734d6f53e029e360987 at R$6,081.54, eebb5dda148d3893cdaf5b5ca3040ccb at R$4,764.34, 48e1ac109decbb87765a3eade6854098 at R$4,681.78 and lastly c8460e4251689ba205045f3ea17884a1 at R$4,655.91. The data shows there is customers willing to spend. More information can be gathered to understand what products are being purchased and what the discrepancy can be from customer #1 to #2 of R$6,092.45 and #7 to #8 with a separation of R$1,317.20.

9.
Which states have the highest customer spending?
based off the data, theres three with noticable difference in spending. SP is at the top with R$5,770,266.19. afterwards, with R$3,714,575.74 in difference is the state, RJ at R$2,055,690.45. lastly, with only R$236,412.84 in difference is the state, MG at R$1,819,277.61. Total from the top 10 states was a revenue of R$13,473,558.24 and the top 3 making a total of R$9,645,234.25 making a total of 71% of the total revenue from the top 10 states.

10.
What percentage of customers are repeat customers?
the total customers were 93,358 and a repeat customer base of 2801 leaving a 3% of people who returned to purchase more. 

11.
What is the average number of orders per customer?
The average for orders per customer comes out to being 1.03342. This reinforces the confirmation of 3% in repeat customers. The customers are only purchasing once. There is opportunity to create a retention plan to increase the average order per customer and overall revenue.

12.
Which payment methods are most frequently used?
The most frequent used payment is credit card with 74,586. Next, boleto is 19,191 and voucher comes out at 5,493. lastly, debit card being used the least was at 1,486. 

13.
How recently has each customer purchased?
based on the data, the most recent purchase date for 93,358 unique customres who had actual deliveries. this info allows the company to understand how recently customers have interacted with the business and identify customers who have become inactive. by calculating the number of days since each customer's last purchase, the company can identify opportunities to retain active customers and re-engage inactive customers through targets marketing, promotions, or personalized offers.

14.
How frequently does each customer purchase?
The data shows purchase frequency from 93,358 customers with successful delivery orders. based on the findings 97% purchase only once, 3% make repeating purchases and this therefore reinforces and highlights the opportunity to improve customer retention. 

15.
How much has each customer spent?
A total of 93,358 customers bought products. There is too many customers but to reference the data, the customer with the most spent is $3,664.08 and the one with the least amount spent is $9.59.

16.
How can customers be divided into meaningful segments?

17.
Which customer segments generate the most revenue?

18.
Visualize the distributi4-on of customer spending.

19.
Visualize customer segments and their revenue contribution.
4
20.
Create a correlation heatmap of customer purchasing metrics.
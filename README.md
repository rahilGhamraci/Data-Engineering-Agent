Suggested Prompt:
I need a pipeline that ingests customer transactions from CSV files, stores them in a data warehouse and creates daily sales reports.

Suggested clarification answers:
1. The pipeline will process approximately 3 to 5 million transactions per day. The CSV files are generated daily and range from 1 GB to 3 GB in size.

2. The CSV files follow the schema below:

transaction_id (string)
customer_id (string)
product_id (string)
product_category (string)
quantity (integer)
unit_price (decimal)
total_amount (decimal)
transaction_date (timestamp)
region (string)
payment_method (string)

Example header row:
transaction_id,customer_id,product_id,product_category,quantity,unit_price,total_amount,transaction_date,region,payment_method

3. We would like to use Snowflake as the data warehouse platform. The architecture should remain flexible enough to support migration to BigQuery in the future if required.

4. The daily sales reports should include:
- Total revenue
- Total number of transactions
- Average order value
- Revenue by region
- Revenue by product category
- Top 10 best-selling products
- Number of active customers
- Day-over-day sales growth
- Monthly cumulative revenue

5. The following data quality and transformation rules should be applied:
- Remove duplicate records based on transaction_id
- Reject records with missing customer_id or product_id
- Validate that quantity and total_amount are positive values
- Standardize all timestamps to UTC
- Handle missing values in optional fields using default values
- Verify that total_amount = quantity × unit_price
- Trim leading and trailing spaces from text fields
- Log all invalid records for auditing and monitoring purposes
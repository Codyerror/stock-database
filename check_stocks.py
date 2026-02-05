import sqlite3
import pandas as pd

# 连接数据库
conn = sqlite3.connect('stock_data.db')

# 查询前100个股票代码
print("数据库中前100个股票代码:")
stocks = pd.read_sql("SELECT symbol, short_name FROM stock_basic LIMIT 100", conn)
print(stocks)

# 查询股票代码的长度分布
print("\n股票代码长度分布:")
length_counts = pd.read_sql("""
    SELECT LENGTH(symbol) as length, COUNT(*) as count 
    FROM stock_basic 
    GROUP BY length 
    ORDER BY length
""", conn)
print(length_counts)

# 尝试查询一个可能存在的股票
print("\n尝试查询股票代码为'600000'的股票:")
test_stock = pd.read_sql("SELECT * FROM stock_basic WHERE symbol = '600000'", conn)
print(test_stock)

# 尝试查询股票代码为'000001'的股票
print("\n尝试查询股票代码为'000001'的股票:")
test_stock2 = pd.read_sql("SELECT * FROM stock_basic WHERE symbol = '000001'", conn)
print(test_stock2)

# 尝试通过SecurityID查询
print("\n尝试通过SecurityID查询平安银行:")
security_id_query = pd.read_sql("SELECT * FROM stock_basic WHERE security_id = '201000000001'", conn)
print(security_id_query)

# 查询数据库中的交易日期
print("\n数据库中的交易日期范围:")
date_range = pd.read_sql("""
    SELECT MIN(trading_date) as min_date, MAX(trading_date) as max_date
    FROM stock_quote
""", conn)
print(date_range)

# 查询2023-01-03的交易数据
print("\n2023-01-03的交易数据前10条:")
daily_data = pd.read_sql("""
    SELECT q.trading_date, b.symbol, b.short_name, q.close_price, q.change_ratio
    FROM stock_quote q
    JOIN stock_basic b ON q.security_id = b.security_id
    WHERE q.trading_date = '2023-01-03'
    LIMIT 10
""", conn)
print(daily_data)

conn.close()

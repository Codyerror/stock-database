import sqlite3
import pandas as pd
import time

# 连接数据库
conn = sqlite3.connect('stock_data.db')

# 测试1：单股票历史数据查询
def test_single_stock_history():
    print("\n=== 测试1：单股票历史数据查询 ===")
    start_time = time.time()
    
    # 查询平安银行(000001)的历史数据
    query = """
        SELECT q.trading_date, q.open_price, q.high_price, q.low_price, 
               q.close_price, q.volume, q.amount
        FROM stock_quote q
        JOIN stock_basic b ON q.security_id = b.security_id
        WHERE b.symbol = '000001'
        ORDER BY q.trading_date
    """
    
    df = pd.read_sql(query, conn)
    end_time = time.time()
    
    print(f"查询耗时: {end_time - start_time:.4f} 秒")
    print(f"返回数据: {len(df)} 条")
    print(f"数据范围: {df['trading_date'].min()} 到 {df['trading_date'].max()}")
    print("前5条数据:")
    print(df.head())

# 测试2：多股票单日数据查询
def test_multi_stocks_single_date():
    print("\n=== 测试2：多股票单日数据查询 ===")
    start_time = time.time()
    
    # 查询2023-01-03的所有股票数据
    query = """
        SELECT b.symbol, b.short_name, q.trading_date, q.close_price, q.change_ratio
        FROM stock_quote q
        JOIN stock_basic b ON q.security_id = b.security_id
        WHERE q.trading_date = '2023-01-03'
        ORDER BY q.change_ratio DESC
    """
    
    df = pd.read_sql(query, conn)
    end_time = time.time()
    
    print(f"查询耗时: {end_time - start_time:.4f} 秒")
    print(f"返回数据: {len(df)} 条")
    print("涨幅前5名:")
    print(df.head())

# 测试3：日期范围查询
def test_date_range_query():
    print("\n=== 测试3：日期范围查询 ===")
    start_time = time.time()
    
    # 查询2023年1月的平安银行数据
    query = """
        SELECT q.trading_date, q.close_price, q.change_ratio
        FROM stock_quote q
        JOIN stock_basic b ON q.security_id = b.security_id
        WHERE b.symbol = '000001'
        AND q.trading_date BETWEEN '2023-01-01' AND '2023-01-31'
        ORDER BY q.trading_date
    """
    
    df = pd.read_sql(query, conn)
    end_time = time.time()
    
    print(f"查询耗时: {end_time - start_time:.4f} 秒")
    print(f"返回数据: {len(df)} 条")
    print("数据:")
    print(df)

# 测试4：统计信息
def test_statistics():
    print("\n=== 测试4：数据库统计信息 ===")
    
    # 统计股票数量
    stock_count = pd.read_sql("SELECT COUNT(*) as count FROM stock_basic", conn).iloc[0]['count']
    print(f"股票数量: {stock_count}")
    
    # 统计数据总量
    quote_count = pd.read_sql("SELECT COUNT(*) as count FROM stock_quote", conn).iloc[0]['count']
    print(f"交易数据总量: {quote_count}")
    
    # 统计日期范围
    date_range = pd.read_sql("SELECT MIN(trading_date) as min_date, MAX(trading_date) as max_date FROM stock_quote", conn)
    print(f"数据日期范围: {date_range.iloc[0]['min_date']} 到 {date_range.iloc[0]['max_date']}")

# 运行所有测试
if __name__ == "__main__":
    print("开始测试数据库查询性能...")
    test_statistics()
    test_single_stock_history()
    test_multi_stocks_single_date()
    test_date_range_query()
    print("\n测试完成！")
    conn.close()

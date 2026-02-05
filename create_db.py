import sqlite3
import os

# 创建数据库连接
conn = sqlite3.connect('stock_data.db')
cursor = conn.cursor()

# 创建股票基本信息表
cursor.execute('''
CREATE TABLE IF NOT EXISTS stock_basic (
    security_id TEXT PRIMARY KEY,
    symbol TEXT UNIQUE NOT NULL,
    short_name TEXT NOT NULL
)
''')

# 创建股票交易数据表
cursor.execute('''
CREATE TABLE IF NOT EXISTS stock_quote (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    trading_date TEXT NOT NULL,
    security_id TEXT NOT NULL,
    open_price REAL NOT NULL,
    high_price REAL NOT NULL,
    low_price REAL NOT NULL,
    close_price REAL NOT NULL,
    change_ratio REAL,
    limit_status INTEGER,
    volume INTEGER,
    amount REAL,
    turnover_rate1 REAL,
    market_value REAL,
    circulated_market_value REAL,
    amplitude REAL,
    main_net_buy_amount REAL,
    FOREIGN KEY (security_id) REFERENCES stock_basic(security_id)
)
''')

# 创建索引
cursor.execute('CREATE INDEX IF NOT EXISTS idx_stock_quote_date_security ON stock_quote(trading_date, security_id)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_stock_quote_security ON stock_quote(security_id)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_stock_quote_date ON stock_quote(trading_date)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_stock_basic_symbol ON stock_basic(symbol)')

# 提交事务并关闭连接
conn.commit()
conn.close()

print("数据库创建成功！")

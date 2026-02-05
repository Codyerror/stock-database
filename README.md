# 股票数据数据库快速使用指南

## 1. 数据库介绍

本数据库基于SQLite构建，存储了2010-2026年的股票交易数据，旨在提供快速、便捷的股票数据检索功能。

### 主要特性：
- **高性能**：查询响应时间在毫秒级
- **零配置**：无需安装数据库服务
- **易用性**：Python内置支持，集成简单
- **数据完整**：包含1380万+条交易数据，覆盖5800+只股票
- **时间跨度**：2010-01-04 到 2026-02-04

## 2. 环境要求

### 2.1 基本要求
- Python 3.6+
- pandas 库
- SQLite3（Python标准库，无需单独安装）

### 2.2 安装依赖
```bash
pip install pandas
```

## 3. 快速开始

### 3.1 目录结构
```
├── stock_data.db        # 数据库文件
├── stock_db.py          # Python工具类
├── QuickStart.md        # 本指南
└── 其他脚本文件...
```

### 3.2 基本使用

**步骤1：导入工具类**
```python
from stock_db import StockDB
```

**步骤2：连接数据库**
```python
# 使用上下文管理器（推荐）
with StockDB() as db:
    # 数据库操作...

# 或手动连接和关闭
# db = StockDB()
# # 数据库操作...
# db.close()
```

**步骤3：执行查询**
```python
# 获取数据库信息
info = db.get_db_info()
print(info)

# 获取单股票历史数据
history = db.get_stock_history('1', '2023-01-01', '2023-01-31')
print(history)
```

## 4. 核心功能示例

### 4.1 获取单股票历史数据

**功能说明**：获取指定股票在指定时间范围内的历史交易数据。

**示例代码**：
```python
# 获取平安银行(1)从2023年1月到2023年3月的数据
with StockDB() as db:
    data = db.get_stock_history(
        symbol='1',           # 股票代码
        start_date='2023-01-01',  # 开始日期
        end_date='2023-03-31'     # 结束日期
    )
    print(f"获取到 {len(data)} 条数据")
    print(data.head())  # 显示前5条数据

    # 获取所有历史数据（不指定日期范围）
    all_data = db.get_stock_history('1')
    print(f"总历史数据：{len(all_data)} 条")
    print(f"数据时间范围：{all_data['trading_date'].min()} 到 {all_data['trading_date'].max()}")
```

### 4.2 获取单日所有股票数据

**功能说明**：获取指定日期的所有股票数据，按涨幅排序。

**示例代码**：
```python
# 获取2023年1月3日的所有股票数据，只返回前20条
with StockDB() as db:
    data = db.get_stocks_by_date(
        trading_date='2023-01-03',  # 交易日期
        limit=20  # 返回数据条数限制
    )
    print(f"获取到 {len(data)} 条数据")
    print(data)
```

### 4.3 多股票对比查询

**功能说明**：同时查询多个股票在指定时间范围内的数据，便于对比分析。

**示例代码**：
```python
# 对比平安银行(1)和浦发银行(600000)在2023年1月的表现
with StockDB() as db:
    data = db.get_stocks_comparison(
        symbols=['1', '600000'],  # 股票代码列表
        start_date='2023-01-01',  # 开始日期
        end_date='2023-01-31'     # 结束日期
    )
    print(f"获取到 {len(data)} 条数据")
    print(data)

    # 数据可视化（需要安装matplotlib）
    # import matplotlib.pyplot as plt
    # 
    # # 按股票分组绘图
    # for symbol, group in data.groupby('symbol'):
    #     plt.plot(group['trading_date'], group['close_price'], label=group['short_name'].iloc[0])
    # 
    # plt.title('股票价格对比')
    # plt.xlabel('日期')
    # plt.ylabel('收盘价')
    # plt.legend()
    # plt.xticks(rotation=45)
    # plt.tight_layout()
    # plt.show()
```

### 4.4 搜索股票

**功能说明**：根据关键词搜索股票。

**示例代码**：
```python
# 搜索包含'银行'的股票
with StockDB() as db:
    results = db.search_stock('银行')
    print(f"找到 {len(results)} 个结果")
    print(results)

# 搜索包含'科技'的股票
with StockDB() as db:
    results = db.search_stock('科技')
    print(f"找到 {len(results)} 个结果")
    print(results.head(10))  # 只显示前10个
```

### 4.5 获取股票列表

**功能说明**：获取数据库中的股票列表。

**示例代码**：
```python
# 获取股票列表，只返回前50个
with StockDB() as db:
    stocks = db.get_stock_list(limit=50)
    print(f"数据库中有 {len(stocks)} 只股票")
    print(stocks)
```

## 5. 数据库统计信息

**功能说明**：获取数据库的基本统计信息。

**示例代码**：
```python
with StockDB() as db:
    info = db.get_db_info()
    print("数据库统计信息：")
    print(f"股票数量：{info['stock_count']}")
    print(f"交易数据总量：{info['quote_count']}")
    print(f"数据时间范围：{info['date_range']}")
```

## 6. 数据字段说明

### 6.1 股票基本信息表 (stock_basic)
| 字段名 | 类型 | 说明 |
|-------|------|------|
| security_id | TEXT | 证券ID（唯一标识） |
| symbol | TEXT | 股票代码 |
| short_name | TEXT | 股票名称 |

### 6.2 股票交易数据表 (stock_quote)
| 字段名 | 类型 | 说明 |
|-------|------|------|
| id | INTEGER | 自增主键 |
| trading_date | TEXT | 交易日期 |
| security_id | TEXT | 证券ID |
| open_price | REAL | 开盘价 |
| high_price | REAL | 最高价 |
| low_price | REAL | 最低价 |
| close_price | REAL | 收盘价 |
| change_ratio | REAL | 涨跌幅 |
| limit_status | INTEGER | 涨跌停状态 |
| volume | INTEGER | 成交量 |
| amount | REAL | 成交额 |
| turnover_rate1 | REAL | 换手率 |
| market_value | REAL | 市值 |
| circulated_market_value | REAL | 流通市值 |
| amplitude | REAL | 振幅 |
| main_net_buy_amount | REAL | 主力净流入 |

## 7. 常见问题解答

### Q1: 如何确定股票代码格式？

**A**：数据库中的股票代码格式如下：
- 深市股票：如平安银行，代码为'1'（而非'000001'）
- 沪市股票：如浦发银行，代码为'600000'
- 创业板股票：如宁德时代，代码为'300750'

**建议**：使用`search_stock`函数搜索股票，或使用`get_stock_list`查看股票代码。

### Q2: 为什么查询某些日期没有数据？

**A**：可能的原因：
- 该日期是周末或节假日，股市休市
- 数据尚未导入到数据库中

**建议**：使用`get_db_info`函数查看数据库的数据时间范围。

### Q3: 如何提高查询性能？

**A**：
- 尽量指定日期范围，减少返回数据量
- 使用`limit`参数限制返回数据条数
- 只查询必要的字段（通过SQL语句自定义）
- 对于频繁查询的结果，可以缓存到内存中

### Q4: 如何处理大量数据的分析？

**A**：
- 使用pandas的分块处理功能
- 考虑使用更强大的数据库（如PostgreSQL）
- 对于复杂分析，考虑使用专业的数据分析工具

### Q5: 数据库文件太大，如何优化？

**A**：
- 定期清理不需要的数据
- 考虑使用SQLite的VACUUM命令压缩数据库
- 对于超大规模数据，考虑分库分表

## 8. 高级使用技巧

### 8.1 自定义SQL查询

对于复杂查询，可以直接使用SQL语句：

```python
import sqlite3
import pandas as pd

# 连接数据库
conn = sqlite3.connect('stock_data.db')

# 自定义SQL查询
custom_query = """
    SELECT b.symbol, b.short_name, AVG(q.close_price) as avg_price,
           MAX(q.high_price) as max_price, MIN(q.low_price) as min_price
    FROM stock_quote q
    JOIN stock_basic b ON q.security_id = b.security_id
    WHERE q.trading_date BETWEEN '2023-01-01' AND '2023-01-31'
    GROUP BY b.symbol
    HAVING AVG(q.close_price) > 50
    ORDER BY avg_price DESC
    LIMIT 20
"""

# 执行查询
df = pd.read_sql(custom_query, conn)
print(df)

# 关闭连接
conn.close()
```

### 8.2 数据可视化

结合matplotlib进行数据可视化：

```python
import matplotlib.pyplot as plt
from stock_db import StockDB

# 获取数据
with StockDB() as db:
    data = db.get_stock_history('1', '2023-01-01', '2023-06-30')

# 绘制K线图（简化版）
plt.figure(figsize=(12, 6))
plt.plot(data['trading_date'], data['close_price'], 'b-', label='收盘价')
plt.plot(data['trading_date'], data['open_price'], 'g-', label='开盘价')
plt.title('平安银行股价走势 (2023年上半年)')
plt.xlabel('日期')
plt.ylabel('价格')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 绘制成交量
plt.figure(figsize=(12, 4))
plt.bar(data['trading_date'], data['volume'], color='gray', alpha=0.7)
plt.title('平安银行成交量 (2023年上半年)')
plt.xlabel('日期')
plt.ylabel('成交量')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

### 8.3 与其他库集成

结合TA-Lib进行技术分析：

```python
# 首先安装TA-Lib
# pip install TA-Lib

import talib
from stock_db import StockDB

with StockDB() as db:
    data = db.get_stock_history('1', '2023-01-01', '2023-06-30')

# 计算移动平均线
data['MA5'] = talib.SMA(data['close_price'], timeperiod=5)
data['MA20'] = talib.SMA(data['close_price'], timeperiod=20)
data['MA60'] = talib.SMA(data['close_price'], timeperiod=60)

# 计算MACD
macd, macd_signal, macd_hist = talib.MACD(data['close_price'])
data['MACD'] = macd
data['MACD_Signal'] = macd_signal
data['MACD_Hist'] = macd_hist

# 计算RSI
data['RSI'] = talib.RSI(data['close_price'], timeperiod=14)

# 显示结果
print(data[['trading_date', 'close_price', 'MA5', 'MA20', 'RSI']].tail())
```

## 9. 最佳实践

### 9.1 代码组织

**推荐的代码结构**：

```python
# 数据分析脚本示例
from stock_db import StockDB
import pandas as pd
import matplotlib.pyplot as plt

class StockAnalyzer:
    def __init__(self):
        self.db = StockDB()
    
    def analyze_stock(self, symbol, start_date, end_date):
        """分析单个股票"""
        data = self.db.get_stock_history(symbol, start_date, end_date)
        # 分析逻辑...
        return data
    
    def compare_stocks(self, symbols, start_date, end_date):
        """对比多个股票"""
        data = self.db.get_stocks_comparison(symbols, start_date, end_date)
        # 对比逻辑...
        return data
    
    def close(self):
        self.db.close()

# 使用示例
if __name__ == "__main__":
    analyzer = StockAnalyzer()
    
    try:
        # 分析平安银行
        pingan_data = analyzer.analyze_stock('1', '2023-01-01', '2023-12-31')
        print(f"平安银行分析完成，数据量：{len(pingan_data)}")
        
        # 对比银行股
        bank_data = analyzer.compare_stocks(
            ['1', '600000', '601398'],  # 平安银行、浦发银行、工商银行
            '2023-01-01', '2023-12-31'
        )
        print(f"银行股对比完成，数据量：{len(bank_data)}")
    finally:
        analyzer.close()
```

### 9.2 性能优化

**推荐的性能优化方法**：

1. **使用连接池**：对于频繁的数据库操作
2. **缓存热点数据**：使用lru_cache或Redis
3. **批量操作**：减少数据库连接次数
4. **索引优化**：确保查询使用了合适的索引
5. **数据预处理**：提前计算常用指标

### 9.3 数据安全

**推荐的安全措施**：

1. **备份数据库**：定期备份`stock_data.db`文件
2. **权限控制**：限制数据库文件的访问权限
3. **输入验证**：对用户输入进行验证，防止SQL注入
4. **数据加密**：对于敏感数据进行加密存储
5. **日志记录**：记录重要的操作日志

## 10. 故障排除

### 10.1 常见错误及解决方法

| 错误信息 | 可能原因 | 解决方法 |
|---------|---------|--------|
| `database is locked` | 数据库被其他进程占用 | 关闭其他使用数据库的进程 |
| `no such table` | 表结构不存在 | 重新运行`create_db.py`创建表结构 |
| `no such column` | 列名错误 | 检查SQL语句中的列名拼写 |
| `Python memory error` | 数据量过大 | 增加内存或分批处理数据 |
| `ImportError: No module named 'stock_db'` | 模块导入错误 | 确保`stock_db.py`在Python路径中 |

### 10.2 调试技巧

1. **启用SQLite日志**：
   ```python
   import sqlite3
   conn = sqlite3.connect('stock_data.db')
   conn.set_trace_callback(print)  # 打印所有SQL语句
   ```

2. **检查数据库结构**：
   ```python
   import sqlite3
   conn = sqlite3.connect('stock_data.db')
   cursor = conn.cursor()
   
   # 检查表结构
   cursor.execute("PRAGMA table_info(stock_basic)")
   print(cursor.fetchall())
   
   cursor.execute("PRAGMA table_info(stock_quote)")
   print(cursor.fetchall())
   ```

3. **检查索引**：
   ```python
   import sqlite3
   conn = sqlite3.connect('stock_data.db')
   cursor = conn.cursor()
   
   # 检查索引
   cursor.execute("SELECT name FROM sqlite_master WHERE type='index'")
   print(cursor.fetchall())
   ```

## 11. 总结

本数据库为股票数据分析提供了便捷、高效的解决方案。通过本指南，您应该能够：

1. 快速连接和使用股票数据库
2. 执行基本的股票数据查询
3. 进行简单的数据分析和可视化
4. 解决常见的使用问题

如果您有任何问题或建议，欢迎提出反馈。祝您使用愉快！

---

**更新日志**：
- 2026-02-05：初始版本
- 数据范围：2010-01-04 到 2026-02-04
- 股票数量：5844只
- 数据总量：13,847,246条

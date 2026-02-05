import sqlite3
import pandas as pd

class StockDB:
    """
    股票数据库操作类
    提供常用的股票数据查询功能
    """
    
    def __init__(self, db_path='stock_data.db'):
        """
        初始化数据库连接
        :param db_path: 数据库文件路径
        """
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
    
    def get_stock_history(self, symbol, start_date=None, end_date=None):
        """
        获取单股票历史数据
        :param symbol: 股票代码
        :param start_date: 开始日期 (YYYY-MM-DD)
        :param end_date: 结束日期 (YYYY-MM-DD)
        :return: DataFrame 包含历史数据
        """
        query = """
            SELECT q.trading_date, q.open_price, q.high_price, q.low_price, 
                   q.close_price, q.change_ratio, q.volume, q.amount,
                   q.turnover_rate1, q.market_value, q.circulated_market_value,
                   q.amplitude, q.main_net_buy_amount
            FROM stock_quote q
            JOIN stock_basic b ON q.security_id = b.security_id
            WHERE b.symbol = ?
        """
        
        params = [symbol]
        
        if start_date:
            query += " AND q.trading_date >= ?"
            params.append(start_date)
        
        if end_date:
            query += " AND q.trading_date <= ?"
            params.append(end_date)
        
        query += " ORDER BY q.trading_date"
        
        return pd.read_sql(query, self.conn, params=params)
    
    def get_stocks_by_date(self, trading_date, limit=None):
        """
        获取指定日期的所有股票数据
        :param trading_date: 交易日期 (YYYY-MM-DD)
        :param limit: 返回数据条数限制
        :return: DataFrame 包含指定日期的股票数据
        """
        query = """
            SELECT b.symbol, b.short_name, q.trading_date, q.open_price, q.high_price,
                   q.low_price, q.close_price, q.change_ratio, q.volume, q.amount
            FROM stock_quote q
            JOIN stock_basic b ON q.security_id = b.security_id
            WHERE q.trading_date = ?
            ORDER BY q.change_ratio DESC
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        return pd.read_sql(query, self.conn, params=[trading_date])
    
    def get_stocks_comparison(self, symbols, start_date, end_date):
        """
        多股票对比查询
        :param symbols: 股票代码列表
        :param start_date: 开始日期 (YYYY-MM-DD)
        :param end_date: 结束日期 (YYYY-MM-DD)
        :return: DataFrame 包含多股票对比数据
        """
        placeholders = ','.join(['?'] * len(symbols))
        
        query = f"""
            SELECT b.symbol, b.short_name, q.trading_date, q.close_price, q.change_ratio
            FROM stock_quote q
            JOIN stock_basic b ON q.security_id = b.security_id
            WHERE b.symbol IN ({placeholders})
            AND q.trading_date BETWEEN ? AND ?
            ORDER BY q.trading_date, b.symbol
        """
        
        params = symbols + [start_date, end_date]
        return pd.read_sql(query, self.conn, params=params)
    
    def get_stock_list(self, limit=None):
        """
        获取股票列表
        :param limit: 返回数据条数限制
        :return: DataFrame 包含股票列表
        """
        query = "SELECT symbol, short_name FROM stock_basic"
        
        if limit:
            query += f" LIMIT {limit}"
        
        return pd.read_sql(query, self.conn)
    
    def search_stock(self, keyword):
        """
        根据关键词搜索股票
        :param keyword: 搜索关键词
        :return: DataFrame 包含搜索结果
        """
        query = """
            SELECT symbol, short_name
            FROM stock_basic
            WHERE symbol LIKE ? OR short_name LIKE ?
            LIMIT 100
        """
        
        params = [f'%{keyword}%', f'%{keyword}%']
        return pd.read_sql(query, self.conn, params=params)
    
    def get_db_info(self):
        """
        获取数据库信息
        :return: dict 包含数据库统计信息
        """
        # 统计股票数量
        stock_count = pd.read_sql("SELECT COUNT(*) as count FROM stock_basic", self.conn).iloc[0]['count']
        
        # 统计数据总量
        quote_count = pd.read_sql("SELECT COUNT(*) as count FROM stock_quote", self.conn).iloc[0]['count']
        
        # 统计日期范围
        date_range = pd.read_sql("SELECT MIN(trading_date) as min_date, MAX(trading_date) as max_date FROM stock_quote", self.conn)
        min_date = date_range.iloc[0]['min_date']
        max_date = date_range.iloc[0]['max_date']
        
        return {
            'stock_count': stock_count,
            'quote_count': quote_count,
            'date_range': f'{min_date} 到 {max_date}'
        }
    
    def close(self):
        """
        关闭数据库连接
        """
        if self.conn:
            self.conn.close()
    
    def __enter__(self):
        """
        支持上下文管理器
        """
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        上下文管理器退出时关闭连接
        """
        self.close()

# 使用示例
if __name__ == "__main__":
    print("=== 股票数据库使用示例 ===")
    
    with StockDB() as db:
        # 获取数据库信息
        info = db.get_db_info()
        print(f"数据库信息: {info}")
        
        # 获取平安银行历史数据
        print("\n1. 获取平安银行(1)历史数据:")
        history = db.get_stock_history('1', '2023-01-01', '2023-01-31')
        print(f"返回 {len(history)} 条数据")
        print(history.head())
        
        # 获取2023-01-03的股票数据
        print("\n2. 获取2023-01-03的涨幅前10名股票:")
        daily_data = db.get_stocks_by_date('2023-01-03', limit=10)
        print(daily_data)
        
        # 多股票对比
        print("\n3. 平安银行和浦发银行对比:")
        comparison = db.get_stocks_comparison(['1', '600000'], '2023-01-01', '2023-01-10')
        print(comparison)
        
        # 搜索股票
        print("\n4. 搜索包含'银行'的股票:")
        search_result = db.search_stock('银行')
        print(search_result.head(20))

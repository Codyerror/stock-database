import sqlite3
import pandas as pd
import os
import glob

# 数据库连接
conn = sqlite3.connect('stock_data.db')

# 获取所有CSV文件
csv_files = glob.glob('*.csv')
print(f"找到 {len(csv_files)} 个CSV文件")

# 处理每个CSV文件
for csv_file in csv_files:
    print(f"\n处理文件: {csv_file}")
    
    try:
        # 读取CSV文件
        df = pd.read_csv(csv_file)
        print(f"读取到 {len(df)} 条数据")
        
        # 提取股票基本信息
        stock_info = df[['SecurityID', 'Symbol', 'ShortName']].drop_duplicates()
        stock_info.columns = ['security_id', 'symbol', 'short_name']
        print(f"提取到 {len(stock_info)} 个股票基本信息")
        
        # 插入股票基本信息（使用UPSERT避免重复）
        for _, row in stock_info.iterrows():
            try:
                conn.execute('''
                    INSERT OR IGNORE INTO stock_basic (security_id, symbol, short_name)
                    VALUES (?, ?, ?)
                ''', (row['security_id'], row['symbol'], row['short_name']))
            except Exception as e:
                pass
        conn.commit()
        
        # 准备交易数据
        quote_data = df[[
            'TradingDate', 'SecurityID', 'OpenPrice', 'HighPrice', 'LowPrice', 
            'ClosePrice', 'ChangeRatio', 'LimitStatus', 'Volume', 'Amount', 
            'TurnoverRate1', 'MarketValue', 'CirculatedMarketValue', 'Amplitude', 
            'MainNetBuyAmount'
        ]]
        quote_data.columns = [
            'trading_date', 'security_id', 'open_price', 'high_price', 'low_price', 
            'close_price', 'change_ratio', 'limit_status', 'volume', 'amount', 
            'turnover_rate1', 'market_value', 'circulated_market_value', 'amplitude', 
            'main_net_buy_amount'
        ]
        
        # 批量插入交易数据
        batch_size = 10000
        total_rows = len(quote_data)
        
        for i in range(0, total_rows, batch_size):
            batch = quote_data[i:i+batch_size]
            batch.to_sql('stock_quote', conn, if_exists='append', index=False)
            print(f"已导入 {min(i+batch_size, total_rows)}/{total_rows} 条数据")
        
        conn.commit()
        print(f"文件 {csv_file} 处理完成")
        
    except Exception as e:
        print(f"处理文件 {csv_file} 时出错: {e}")
        conn.rollback()

# 关闭连接
conn.close()
print("\n所有文件处理完成！")

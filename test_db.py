import pymysql

try:
    conn = pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='',
        database='test123',
        port=3306
    )
    print('✅ Successfully connected to test123 database!')
    conn.close()
except Exception as e:
    print(f'❌ Connection failed: {e}')

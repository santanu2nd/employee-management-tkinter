import oracledb

# Initialize Oracle client; update the lib_dir path if needed
oracledb.init_oracle_client(lib_dir=r"C:\instantclient-basic-windows.x64-23.9.0.25.07\instantclient_23_9")

def get_connection():
    conn = oracledb.connect(
        user="Scott",                 # your username
        password="Oracle1234",        # your password
        dsn="localhost:1521/orcl"     # host:port/service_name
    )
    return conn

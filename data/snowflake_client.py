from config.snowflake_config import init_snowflake_connection

def init_snowflake_connection_wrapper(passcode):
    return init_snowflake_connection(passcode)

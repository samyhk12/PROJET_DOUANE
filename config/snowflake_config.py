import snowflake.connector

def init_snowflake_connection(passcode):
    try:
        conn = snowflake.connector.connect(
            user='GORILLA',
            password='#Nelya01112019',
            account='SFEDU02-BEB59430',
            warehouse='GORILLA_WH',
            database='PROJET_DOUANE',
            schema='DATA_DOUANE',
            passcode=passcode
        )
        return conn
    except Exception as e:
        print("Erreur connexion Snowflake:", e)
        return None

import os,json,datetime,logging

# import psycopg2

import pandas as pd
# from dotenv import load_dotenv


logging.basicConfig(level = logging.INFO)

logger = logging.getLogger()

DB_CONFIG = {
    'host' : os.getenv('DB_HOST')
}

def connectPG():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor
        logging.info("Connected")

    except Exception as e:
        print(f"Error as {e}")

    finally:
        conn.close()

# - `deployments.json`: Semi-structured JSON objects detailing service deployments.
# - `usage_events.csv`: A structured CSV file tracking user interactions with services.

def dataRead():

    # path = "/Users/georgian/stackGraurdianAssement"
    logger.info("read deployements Json")
    file_path = "/Users/georgian/stackGraurdianAssement/deployements.json"
    file_path2 = "/Users/georgian/stackGraurdianAssement/system_logs.log"
    file_path3 = "/Users/georgian/stackGraurdianAssement/usage_events.csv"
    try:
        with open(file_path, 'r') as f:
            deployements = json.load(f)
            # Source Schema : D1
            
            # Source Schema : D2
            # Schema Validation Function : Schema of Target Tables vs Schema of Source Tables

            # print(deployements)
    except Exception as e:
        logger.error(f"Error here {e}")

    try:
        df = pd.read_csv(file_path3)
        print(df)
    except Exception as e:
        logger.error("Error")                

    

if __name__ == "__main__":
    dataRead()
    # connectPG()
    # pass

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy import text
from .utils import setup_logger
import pandas as pd


logger = setup_logger('pyflow.loaders', '../pyflow.log')

def create_connection():
    
    load_dotenv()
    host = os.getenv('DB_HOST')
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    port = os.getenv('DB_PORT')
    db = os.getenv('DB_NAME')
    logger.info(f"Starting database connection to {db}")
    try:
        connection_url = URL.create(
            drivername="mysql+pymysql",
            username=user,
            password=password,
            host=host,
            port=int(port),
            database=db
        )
        
        engine = create_engine(connection_url)
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info(f"Successfully Connected to {db}")
        return engine
    
    except Exception:
        logger.exception("Database connection failure")
        raise
    
    

def load_data(df,table_name,engine,if_exists = 'fail'):
    logger.info("starting data load")
   
    if if_exists not in ('fail' , 'append' , 'replace'):
        raise ValueError (f"Unsupported if_exists mode : {if_exists}")
            
    else:
        try:
            rows_written = df.to_sql(name = table_name , con = engine , if_exists = if_exists , index = False)
            logger.info(f"Successfully loaded {rows_written} rows into {table_name}")            
            return rows_written
            
        except Exception:
            logger.exception("database loading failed!")
            raise
    
    
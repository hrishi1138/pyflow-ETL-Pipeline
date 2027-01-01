import pandas as pd
import os
from .utils import setup_logger


def extract_csv(file_path , encoding='utf-8' , delimiter = ',' , nrows=None ):
    return pd.read_csv(file_path , encoding= encoding , delimiter = delimiter , nrows=nrows)

def extract_json(file_path , encoding = 'utf-8' , orient = 'records' , lines = False):
    return pd.read_json(file_path , encoding= encoding , orient= orient , lines=lines)

def extract_parquet(file_path , columns= None):
    return pd.read_parquet(file_path,columns=columns )

def extract_excel(file_path , sheet_name = 0 , usecols = None , nrows = None):
    return pd.read_excel(file_path , sheet_name=sheet_name , usecols= usecols , nrows=nrows)

logger = setup_logger("pyflow.extractors" , '../pyflow.log')

def extract_data(file_path , **kwargs):
    file_ext = os.path.splitext(file_path)[1].lower()
    logger.info(f"Detected file_format {file_ext}")
    
    try:
        logger.info(f"Starting Extraction {file_path}")
        
        if file_ext == ".csv":
            df =  extract_csv(file_path , **kwargs)
            logger.info(f"successfully extracted {file_path}")
            return df
        
        elif file_ext == ".json":
            df =  extract_json(file_path , **kwargs)
            logger.info(f"successfully extracted {file_path}")
            return df
            
        elif file_ext == ".parquet":
            df =  extract_parquet(file_path , **kwargs)
            logger.info(f"successfully extracted {file_path}")
            return df
            
        elif file_ext == ".xls" or file_ext == ".xlsx":
            df =  extract_excel(file_path, **kwargs)
            logger.info(f"successfully extracted {file_path}")
            return df
            
        else:
            raise ValueError(f"Unsupported file format : {file_ext}")

    except Exception:
        logger.exception(f"Extraction failed for {file_path}")
        raise 
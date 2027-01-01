import os
import logging
import json
import yaml

def setup_logger(name,log_file,level = logging.INFO):
    
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    if not logger.handlers:
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
        file_handler = logging.FileHandler(log_file , encoding = "utf-8")
        file_handler.setFormatter(formatter)

        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)
    
    return logger

    


def load_config(config_path):
    file_ext = os.path.splitext(config_path)[1].lower()

    if file_ext == ".json":
        try :
            with open(config_path,'r',encoding="utf-8") as file:
                data = json.load(file)
                return data
        
        except FileNotFoundError:
            raise
            
        except json.JSONDecodeError:
            raise
        
    elif file_ext == ".yaml" or file_ext == ".yml":
        try:
            with open(config_path,'r',encoding="utf-8") as file:
                data = yaml.safe_load(file)
                return data
            
        except FileNotFoundError:
            raise
        
        except yaml.YAMLError:
            raise
        
    else:
        raise ValueError(f"Unsupported configuration format : {file_ext}")
            

    
        
        
    
    
    
    
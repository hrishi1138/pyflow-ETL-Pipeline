from .utils import setup_logger

import pandas as pd


#required_columns = ["id", "name", "salary"]

def validate_columns(df , required_columns):
    columns = set(df.columns)
    missing_columns = set(required_columns) - columns
    if missing_columns == set():
        return True
    else:
        raise ValueError (f"Missing Required columns : {missing_columns}")
    
    
def validate_nulls(df , required_columns):
    for col in required_columns:
        if df[col].isnull().sum() != 0:
            raise ValueError (f"Null value in {col} column")
    return True

#expected_dtypes = {
#    "passenger_count": "int64",
#    "fare_amount": "float64"
#}

def validate_dtypes(df , expected_dtypes):
    for col in expected_dtypes:
        if str(df[col].dtype) != str(expected_dtypes[col]):
            raise ValueError (f"different dtype for the column : {col} \n Expected datatype : {expected_dtypes[col]} \n Actual Datatype : {df[col].dtype}")
    return True

def validate_duplicates(df, required_columns):
    duplicates_count = df.duplicated(subset = required_columns).sum()
    if duplicates_count != 0 :
        raise ValueError (f"{duplicates_count} duplicate records were found!!")
    return True


#expected_ranges = {
#    "passenger_count": (1, 6),
#    "fare_amount": (0, 500),
#    "trip_distance": (0, 100)
#}
def validate_ranges(df , expected_ranges):
    for col in expected_ranges:
        if expected_ranges[col][0] > min(df[col]) or expected_ranges[col][1] < max(df[col]):
            raise ValueError (f"Diffrent ranges in column : {col}")
    return True


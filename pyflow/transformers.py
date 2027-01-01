import pandas as pd

def remove_duplicates(df , subset = None , keep = 'first'):
    df = df.drop_duplicates(subset = subset , keep = keep)
    return df



def handle_nulls(df, strategy = "drop" , fill_value = None , columns = None):
    
    if columns is not None:
        missing_columns = set(columns) - set(df.columns)
        if missing_columns:
            raise ValueError(f"Columns do not exist: {missing_columns}")
    
    if strategy == 'drop':
        if columns == []:
            return df.copy()

        clean_df = df.dropna(subset=columns)
        return clean_df
            
    
    elif strategy == "constant":
        if fill_value is not None:
            if columns is None:
                clean_df = df.fillna(fill_value)
                return clean_df
            else:
                clean_df = df.copy()
                for col in columns:
                    clean_df[col] = df[col].fillna(fill_value)
                return clean_df

        else:
            raise ValueError (f"A fill_value is required for the constant strategy")

        
    elif strategy == "mean":
        clean_df = df.copy()
        numeric_df = df.select_dtypes(include = 'number').copy()
        if columns is None :
            for col in numeric_df.columns:
                mean = numeric_df[col].mean()
                numeric_df[col] = numeric_df[col].fillna(mean)
                clean_df[col] = numeric_df[col]
            return clean_df
        else:
            for col in columns:
                if col not in clean_df.columns:
                    raise ValueError(f"Column does not exist: {col}")
                if col in numeric_df.columns:
                    mean = numeric_df[col].mean()
                    numeric_df[col] = numeric_df[col].fillna(mean)
                    clean_df[col] = numeric_df[col]
                else:
                    raise ValueError (f"non numeric column detected : {col}")
            return clean_df
                
            
    
    elif strategy == "median":
        clean_df = df.copy()
        numeric_df = df.select_dtypes(include = 'number').copy()
        if columns is None:
            for col in numeric_df.columns:
                median = numeric_df[col].median()
                numeric_df[col] = numeric_df[col].fillna(median)
                clean_df[col] = numeric_df[col]
            return clean_df
        else:
            for col in columns:
                if col not in clean_df.columns:
                    raise ValueError(f"Column does not exist: {col}")
                if col in numeric_df.columns:
                    median = numeric_df[col].median()
                    numeric_df[col] = numeric_df[col].fillna(median)
                    clean_df[col] = numeric_df[col]
                else:
                    raise ValueError (f'non numeric column detected :{col}')
            return clean_df

                    
            
    elif strategy == 'mode':
        clean_df = df.copy()
        if columns is None:
            for col in df:
                mode = clean_df[col].mode()
                if mode.empty:
                    raise ValueError(f"No mode available for column: {col}")
                else:
                    clean_df[col] = clean_df[col].fillna(mode.iloc[0])
            return clean_df
        else:
            
            for col in columns:
                mode = clean_df[col].mode()
                if mode.empty:
                    raise ValueError(f"No mode available for column: {col}")
                else:
                    clean_df[col] = clean_df[col].fillna(mode.iloc[0])
            return clean_df
            
                
    else:
       raise ValueError (f"Unsupported Strategy : {strategy}")
        

#dtype_mapping = {
#    "fare_amount": "float",
#   "passenger_count": "int",
#    "pickup_datetime": "datetime"
#}

def convert_dtypes(df , dtype_mapping):
    clean_df = df.copy()
    for col in dtype_mapping:
        if dtype_mapping[col] in ('int', 'float','string','str'):
            clean_df[col] = clean_df[col].astype(dtype_mapping[col])
        elif dtype_mapping[col] == 'datetime':
            clean_df[col] = pd.to_datetime(clean_df[col])
        else:
            raise ValueError (f"Unsupported datatype : {dtype_mapping[col]}")
        
    return clean_df

#column_mapping = {
#    "passenger_count": "passengers",
#    "fare_amount": "fare"
#}

def rename_columns(df , column_mapping):
    return df.rename(columns = column_mapping)


def filter_data(df,condition):
    return df[condition]


#df["fare_amount"] / df["trip_distance"]

def create_column(df,column_name,calculation):
    clean_df = df.copy()
    clean_df[column_name] = calculation
    
    return clean_df
        
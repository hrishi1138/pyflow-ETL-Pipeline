from .utils import load_config
from .extractors import extract_data
from .validators import ( validate_columns , validate_dtypes , validate_duplicates ,validate_nulls , validate_ranges)
from .transformers import handle_nulls , remove_duplicates , convert_dtypes ,rename_columns , filter_data , create_column
from .loaders import create_connection, load_data
import operator
import numpy as np

def run_pipeline(config_path):
    config = load_config(config_path)
    file_path = config['source']['file_path']
    options = config['source']['options']
    
    # data extraction
    df = extract_data(file_path , **options)
    
    
    # validation
    validation_config = config['validation']
    
    validate_columns(df , validation_config['required_columns'])
    validate_nulls(df , validation_config['not_null_columns'])
    validate_dtypes(df , validation_config['expected_dtypes'])
    validate_ranges(df , validation_config['expected_ranges'])
    
    
    #transformation
    transformation_config = config['transformations']
    transformed_df = df
    
    duplicate_config = transformation_config['remove_duplicates']
    if duplicate_config['enabled']:
        transformed_df = remove_duplicates(transformed_df,subset=duplicate_config['subset'],keep=duplicate_config['keep'])
    validate_duplicates(transformed_df , validation_config['duplicate_subset'])
    
    null_config = transformation_config['handle_nulls']
    transformed_df = handle_nulls(transformed_df , strategy = null_config['strategy'] , fill_value = null_config.get('fill_value') ,columns=null_config.get('columns'))
    
    dtype_config = transformation_config['convert_dtypes']
    if dtype_config:
        transformed_df = convert_dtypes(transformed_df , dtype_config)
        
    rename_config = transformation_config['rename_columns']
    if rename_config:
        transformed_df = rename_columns(transformed_df , rename_config)
    
        

    
    filter_config = transformation_config['filter_data']

    if filter_config['enabled']:

        operators = {
            ">": operator.gt,
            "<": operator.lt,
            ">=": operator.ge,
            "<=": operator.le,
            "==": operator.eq,
            "!=": operator.ne
        }

        conditions = filter_config['conditions']
        condition_list = []

        for condition in conditions:
            col = condition['column']
            op = condition['operator']
            value = condition['value']

            if col not in transformed_df.columns:
                raise ValueError(f"Column does not exist: {col}")

            if op not in operators:
                raise ValueError(f"Unsupported operator: {op}")

            condition_result = operators[op](transformed_df[col], value)
            condition_list.append(condition_result)

        if condition_list:
            filter_logic = filter_config['logic']

            if filter_logic not in ('and', 'or'):
                raise ValueError(f"Unsupported filter logic: {filter_logic}")

            combined_condition = condition_list[0]

            for condition in condition_list[1:]:
                if filter_logic == 'and':
                    combined_condition = combined_condition & condition
                else:
                    combined_condition = combined_condition | condition

            transformed_df = filter_data(transformed_df, combined_condition)
        
        
    create_column_config = transformation_config['create_columns']
    columns = create_column_config['columns']
    if create_column_config['enabled']:
        operators = {
            'add' : operator.add,
            'subtract': operator.sub,
            'multiply' : operator.mul,
            'divide' : operator.truediv
        }
        for col,column_config in columns.items():
            if column_config['operation'] not in operators:
                raise ValueError (f"unsupported operation {column_config['operation']}")
            
            operation = column_config['operation']
            left = column_config['left']
            right = column_config['right']
            
            calculation = operators[operation](transformed_df[left] , transformed_df[right])
            
            transformed_df = create_column(transformed_df ,col,calculation )
            
            
            
            # Check for infinite values in the calculated column
       
            
            
            
            
    # loading
    engine = create_connection()
    table_name = config['destination']['table_name']
    if_exists = config['destination']['if_exists']
    
    rows_written = load_data(transformed_df,table_name=table_name,engine=engine,if_exists=if_exists)
    engine.dispose()
    
    
    return rows_written


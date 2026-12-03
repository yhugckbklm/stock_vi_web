import os
from edgar import Company, set_identity
import pandas as pd
import json

def pull_sec_data(recieved_s_t):
    
    set_identity("dcf nihilis44@gmail.com")
    comppy = Company(recieved_s_t)
    financials = comppy.get_financials()
    
    df_income_i_s = financials.income_statement().to_dataframe().reset_index()
    json_str_i_s = df_income_i_s.to_json(orient="records")
    
    df_income_b_s = financials.balance_sheet().to_dataframe().reset_index()
    json_str_b_s = df_income_b_s.to_json(orient="records")
        
    df_income_c_f_s = financials.cash_flow_statement().to_dataframe().reset_index()
    json_str_c_f_s = df_income_c_f_s.to_json(orient="records")
    
    return {
        "income_statement": json.loads(json_str_i_s),
        "balance_sheet": json.loads(json_str_b_s),
        "cash_flow_statement": json.loads(json_str_c_f_s)
    }

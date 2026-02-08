import pandas as pd
from datetime import datetime, timedelta
import pytz

def process_data(df):
    if df.empty:
        return pd.DataFrame(), pd.DataFrame()
        
    current_time_utc = datetime.now(pytz.utc)
    
    df['REPORTED_AT'] = current_time_utc - pd.to_timedelta(pd.to_numeric(df['ELAPSED'], errors='coerce').fillna(0), unit='m')

    static_cols = [
        'SHIP_ID', 'SHIPNAME', 'SHIPTYPE', 'LENGTH', 'WIDTH', 'DWT', 
        'FLAG', 'GT_SHIPTYPE', 'TYPE_NAME'
    ]
    
    existing_static_cols = [c for c in static_cols if c in df.columns]

    static_df = df[existing_static_cols].copy()

    static_df.columns = [c.lower() for c in static_df.columns]
    
    dynamic_cols = [
        'SHIP_ID', 'REPORTED_AT', 'LAT', 'LON', 'SPEED', 'COURSE', 
        'HEADING', 'ROT', 'STATUS_NAME'
    ]
    existing_dynamic_cols = [c for c in dynamic_cols if c in df.columns]
    
    dynamic_df = df[existing_dynamic_cols].copy()
    
    dynamic_df.columns = [c.lower() for c in dynamic_df.columns]
    
    dynamic_df['speed'] = pd.to_numeric(dynamic_df['speed'], errors='coerce').fillna(0)
    dynamic_df['course'] = pd.to_numeric(dynamic_df['course'], errors='coerce').fillna(0)
    
    return static_df, dynamic_df

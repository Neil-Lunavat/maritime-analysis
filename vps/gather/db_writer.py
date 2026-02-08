import pandas as pd
from database import init_db
from processing import process_data
import os

def save_to_db(df):
    if df is None or df.empty:
        return
        
    from sqlalchemy import text
    
    static_df, dynamic_df = process_data(df)
    
    if static_df.empty or dynamic_df.empty:
        return

    engine = init_db()
    
    try:
        static_df.to_sql('ships_temp', engine, if_exists='replace', index=False)
        with engine.connect() as conn:
            cols = list(static_df.columns)
            cols_str = ', '.join(cols)
            
            conn.execute(text(f"""
                INSERT OR IGNORE INTO ships ({cols_str}, last_updated)
                SELECT {cols_str}, CURRENT_TIMESTAMP FROM ships_temp
            """))
            
            update_clauses = []
            for col in cols:
                if col != 'ship_id':
                    update_clauses.append(
                        f"{col} = COALESCE((SELECT {col} FROM ships_temp WHERE ships_temp.ship_id = ships.ship_id), ships.{col})"
                    )
            
            update_clauses.append("last_updated = CURRENT_TIMESTAMP")
            update_str = ',\n                    '.join(update_clauses)
            
            conn.execute(text(f"""
                UPDATE ships 
                SET {update_str}
                WHERE ship_id IN (SELECT ship_id FROM ships_temp)
            """))
            
            conn.execute(text("DROP TABLE ships_temp"))
            conn.commit()
        
        dynamic_df.to_sql('positions', engine, if_exists='append', 
                          index=False, method='multi', chunksize=10000)
        
    except Exception as e:
        print(e)

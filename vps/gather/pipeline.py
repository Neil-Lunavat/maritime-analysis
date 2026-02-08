from scraper import run_scraper
from db_writer import save_to_db

def run_pipeline():
    result = run_scraper()
    if result is None:
        return
    
    try:
        save_to_db(result)
    except Exception as e:
        pass
    
if __name__ == "__main__":
    run_pipeline()

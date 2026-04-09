from sqlalchemy import create_engine
from etl.etl import fetch_and_clean_sheet_data
from utils.schema import Product
from utils.db import sessionLocal,engine,Base


def load_data_to_db():
  
  session = sessionLocal()

  try:
  
    df = fetch_and_clean_sheet_data()

    df = df.where(df.notna(), None)
    df = df.replace("-", None)

    model_cols = [col.name for col in Product.__table__.columns if col.name != 'id']

    df = df[[col for col in model_cols if col in df.columns]]
    
    records = df.to_dict(orient='records')

    products = [Product(**row) for row in records]

    # Create the table if it doesn't exist
    Base.metadata.create_all(bind=engine)
    
    session.add_all(products)
    session.commit()

    print("Data loaded successfully")

  except Exception as e:
    session.rollback()
    print(f"Error loading data: {e}")

  finally:
    session.close()


if __name__ == "__main__":
    load_data_to_db()

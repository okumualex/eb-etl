import pandas as pd
from etl.google_conn import connect_to_google_sheet

def fetch_and_clean_sheet_data():
    data = connect_to_google_sheet("./credentials/creds.json","Personalise EB Prices","Regular - Non pilot areas")  

    df = pd.DataFrame(data.get_all_records())

    df = df.rename(columns={
    "Product":"product_name",
    "Plan type":"plan_type",
    "Areas":"areas",
    "Down Payment":"down_payment",
    "Payment Period (days)":"payment_period_days",
    "Total Cost of Ownership (TCO)": "total_cost_of_ownership",
    "Daily payment":"daily_payment",
    "Upfront - 1 month":"upfront_1_month",
    "3 months":"upfront_3_months",
    "6 months":"upfront_6_months",
    "9 months":"upfront_9_months",
    "12 months":"upfront_12_months",
    "# of light days after deposit":"light_days_after_deposit"
    
  })

    df = df.replace(r'^\s*$', pd.NA, regex=True)
    
    
    cols_to_check = [col for col in df.columns if col != "product_name"]

    df = df[df[cols_to_check].notna().any(axis=1)]

    clean_columns = ["product_name", "plan_type","areas","down_payment","daily_payment","payment_period_days","total_cost_of_ownership","upfront_1_month",
    "upfront_3_months","upfront_6_months","upfront_9_months","upfront_12_months","light_days_after_deposit"]

    return df[clean_columns]

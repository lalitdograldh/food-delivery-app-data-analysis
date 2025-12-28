from dataFrame import load_and_clean_data
from db import upload_to_mysql

def main():
    # Load and clean data
    df = load_and_clean_data()

    # Upload cleaned data to MySQL
    upload_to_mysql(df) 

if __name__ == "__main__":
    main()


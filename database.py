import sqlite3
import pandas as pd

CSV_FILE="financial_data.csv"
DB_FILE="financial_chatbot.db"

# def setup_database():
#     df=pd.read_csv(CSV_FILE)
#     df.dropna(subset=['Category', 'Question', 'Answer'], inplace=True)
#     df.drop_duplicates(subset=['Question'], inplace=True)
#
#     conn=sqlite3.connect(DB_FILE)
#     df.to_sql('questions',conn,if_exists='replace')
#     conn.close()
#
# if __name__ == "__main__":
#     setup_database()

class DatabaseManager:
    def __init__(self, db_file=DB_FILE):
        self.db_file = db_file

    def setup_from_csv(self, csv_file=CSV_FILE):
        try:
            df=pd.read_csv(csv_file)
            df.dropna(subset=['Category', 'Question', 'Answer'], inplace=True)
            df.drop_duplicates(subset=['Question'], inplace=True)

            conn=sqlite3.connect(self.db_file)
            df.to_sql('questions', conn, if_exists='replace')
            conn.close()
        except FileNotFoundError:
            raise FileNotFoundError("File not found")
        except Exception as e:
            raise e

    def get_all_questions(self):
        conn=sqlite3.connect(self.db_file)
        df=pd.read_sql_query("select * from questions", conn)
        conn.close()
        return df

if __name__ == "__main__":
    db_manager=DatabaseManager(DB_FILE)

    try:
        count=db_manager.setup_from_csv(CSV_FILE)
        print(count, "questions")
    except Exception as e:
        print(e)


import sqlite3
from socketserver import ThreadingTCPServer

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

THRESHOLD=0.5

# conn=sqlite3.connect('financial_chatbot.db')
# df=pd.read_sql_query("SELECT Question, Answer FROM questions", conn)
# conn.close()
#
# vectorizer = TfidfVectorizer(stop_words='english')
# questions_vectors=vectorizer.fit_transform(df['Question'])
#
# print("asking questions")
#
# while True:
#     user_query=input("You: ")
#     if user_query.lower()=='exit':
#         break
#
#     query_vector=vectorizer.transform([user_query])
#
#     query_vector = vectorizer.transform([user_query])
#
#     print("\nUser query vector (non-zero values):")
#     feature_names = vectorizer.get_feature_names_out()
#     vector_array = query_vector.toarray()[0]
#
#     for word, value in zip(feature_names, vector_array):
#         if value > 0:
#             print(f"{word}: {value:.4f}")
#
#     similarity_scores = cosine_similarity(query_vector, questions_vectors)
#     best_match_index=similarity_scores.argmax()
#     confidence=similarity_scores[0][best_match_index]
#
#     if confidence > THRESHOLD:
#         print(f"Bot: {df.iloc[best_match_index]['Answer']}")
#         print(confidence)
#     else:
#         print("Bot: I'm not sure about that. Can you try asking in a different way?")
#         print(confidence)

class FinancialChatBot:
    def __init__(self, db_file='financial_chatbot.db', threshold=THRESHOLD):
        self.db_file = db_file
        self.threshold = threshold
        self.df=None
        self.vectorizer=None
        self.questions_vectors=None

        self._load_data()

    def _load_data(self):
        try:
            conn = sqlite3.connect(self.db_file)
            self.df=pd.read_sql_query("select Question, Answer from questions", conn)
            conn.close()
            self.vectorizer = TfidfVectorizer(stop_words='english')
            self.questions_vectors = self.vectorizer.fit_transform(self.df['Question'])
        except Exception as e:
            print(e)

    def get_response(self, user_query):
        if not user_query:
            return "Please enter a question"
        query_vector=self.vectorizer.transform([user_query])

        similarity_scores=cosine_similarity(query_vector,self.questions_vectors)
        best_match_index=similarity_scores.argmax()
        confidence=similarity_scores[0][best_match_index]

        if confidence>self.threshold:
            response=self.df.iloc[best_match_index]['Answer']
            return response, confidence
        else:
            return "I'm not sure about that. Can you try asking in a different way?", confidence

if __name__=="__main__":
    print("Starting...")
    print("Type 'exit' to exit")

    chatbot=FinancialChatBot()
    while True:
        user_query=input("You: ")
        if user_query.lower()=="exit":
            print("Bye")
            break

        response, confidence=chatbot.get_response(user_query)
        print(f"Bot: {response}")
        print(f"(Confidence: {confidence:.2%})\n")
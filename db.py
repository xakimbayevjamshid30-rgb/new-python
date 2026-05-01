import psycopg2
def db_connect():
    ulash = psycopg2.connect(
        host="localhost", 
        database="restaran",
        user="postgres",
        password="881401288jamshid"   
    )
    return ulash

 

import psycopg as pg
from dotenv import load_dotenv
import os

load_dotenv();

config = {
    # "host":os.getenv("D_HOST"),
    "dbname":os.getenv("D_NAME"),
    "password":os.getenv("D_PASSWORD"),
    "user":os.getenv("D_USER"),
    "port":os.getenv("D_PORT")
} 

conn = None;
cursor = None;

def db_connection():
    try:
        conn = pg.connect(**config)
        if(conn):
            print("database connected successfully")
            return conn;
    except Exception as error:
        return {"message":"error while connecting the database", "error":error}    
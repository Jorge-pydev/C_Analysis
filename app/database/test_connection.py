# app/database/test_connection.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

TEST_DATABASE_URL = "sqlite:///./test.db"  # o "sqlite:///:memory:" si prefieres

engine_test = create_engine(
    TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionTest = sessionmaker(autocommit=False, autoflush=False, bind=engine_test)


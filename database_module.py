import sqlite3
import json
from datetime import datetime
import os


class DatabaseManager:
    def __init__(self, db_name='phonyt_finance.db'):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        """Initialize database with required tables"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                email TEXT,
                password_hash TEXT,
                full_name TEXT,
                phone TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                transaction_type TEXT,
                amount REAL,
                currency_from TEXT,
                currency_to TEXT,
                converted_amount REAL,
                fee_amount REAL,
                fee_in_usd REAL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')

        # Investment quotes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS investment_quotes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                investment_type TEXT,
                initial_sum REAL,
                monthly_investment REAL,
                period_years INTEGER,
                quote_data TEXT,
                saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')

        # Error logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS error_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                error_type TEXT,
                error_message TEXT,
                stack_trace TEXT,
                user_id INTEGER,
                occurred_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        conn.commit()
        conn.close()

    def save_transaction(self, user_id, transaction_data):
        """Save currency conversion transaction"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO transactions 
            (user_id, transaction_type, amount, currency_from, currency_to, 
             converted_amount, fee_amount, fee_in_usd)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_id, 'currency_conversion',
            transaction_data['amount'],
            transaction_data['from_currency'],
            transaction_data['to_currency'],
            transaction_data['converted_amount'],
            transaction_data['fee_amount'],
            transaction_data['fee_in_usd']
        ))

        conn.commit()
        conn.close()

    def save_investment_quote(self, user_id, quote_data):
        """Save investment quote for future reference"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO investment_quotes 
            (user_id, investment_type, initial_sum, monthly_investment, 
             period_years, quote_data)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            user_id,
            quote_data['investment_type'],
            quote_data['initial_sum'],
            quote_data['monthly_investment'],
            quote_data['period_years'],
            json.dumps(quote_data['results'])
        ))

        conn.commit()
        conn.close()

    def log_error(self, error_type, error_message, stack_trace, user_id=None):
        """Log system errors for diagnostics"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO error_logs 
            (error_type, error_message, stack_trace, user_id)
            VALUES (?, ?, ?, ?)
        ''', (error_type, error_message, stack_trace, user_id))

        conn.commit()
        conn.close()
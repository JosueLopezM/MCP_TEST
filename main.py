import os
from typing import List,Dict, Any, Optional
from datetime import datetime
import psycopg2
from psycopg2.extras import RealDictCursor
from fastmcp import FastMCP

app = FastMCP("company-db-server")

def get_db_connection():
    connection = psycopg2.connect(
        host = os.environ.get("DB_HOST"),
        port = int(os.environ.get("DB_PORT")),
        user = os.environ.get("DB_USER"),
        password = os.environ.get("DB_PASSWORD"),
        database = os.environ("DB_DATABASE"),
        cursor_factory= RealDictCursor
    )

    return connection


@app.tool
def list_employees(limit: int = 5) -> List[Dict[str, Any]]:
    """Listar los empleados"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor
        cursor.execute("""
            SELECT id, name, position, department, salary, hire_date
            FROM employees 
            ORDER BY id 
            LIMIT %s
        """, (limit,))
        rows = cursor.fetchall()
        employees = []
        for row in rows:
            employees.append({
                "id": row['id'],
                "name": row['name'],
                "position": row['position'],
                "department": row['department'],
                "salary": float(row['salary']),
                "hire_date": str(row['hire_date'])
            })
        cursor.close()
        conn.close()
        return employees

    except Exception as e:
        return {
            'error': f'Error al obtener los empleados {str(e)}'
        }




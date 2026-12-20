import sqlite3

def createTable():
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()
    cur.execute("""
                        CREATE TABLE IF NOT EXISTS 
                        pomodoro(
                            label      TEXT,
                            start_time INTEGER, 
                            end_time   INTEGER,
                            duration   REAL 
                        )""")
    conn.commit()
    conn.close()

def addElements(label, start_time, end_time, duration):
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()

    cur.execute("""
            INSERT INTO pomodoro VALUES (?, ?, ?, ?)""",
            (label, start_time, end_time, duration))

    conn.commit()

    print(f"""Datos añadidos a la base de datos: 
            Label:      {label}
            Inicio:     {start_time}, 
            Fin:        {end_time}, 
            Duración:   {duration}, 
          """)
    conn.close()

def showTable():
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()

    cur.execute("SELECT * FROM pomodoro")
    results = cur.fetchall()
    print(results)
    conn.commit()
    conn.close()

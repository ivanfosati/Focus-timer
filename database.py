import sqlite3

#def openConnection(some_func): 
#    with sqlite3.connect("app.db") as connection:
#        some_func()

def createTable():
    with sqlite3.connect("app.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS 
                    pomodoro(
                        label      TEXT,
                        start INTEGER, 
                        end   INTEGER,
                        duration   REAL 
                        )""")
        connection.commit()

def addElements(label, start, end, duration):
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()

    cur.execute("""
            INSERT INTO pomodoro VALUES (?, ?, ?, ?)""",
            (label, start, end, duration))

    conn.commit()

    print(f"""Datos añadidos a la base de datos: 
            Etiqueta:   {label}
            Inicio:     {start}, 
            Fin:        {end}, 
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

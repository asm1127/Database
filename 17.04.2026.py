import sqlite3 as sql

with sql.connect("database.db") as con:
    cur = con.cursor()
    
    #Jadval yaratish
    cur.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        age INTEGER
    )""")
    
    cur.execute("""CREATE TABLE IF NOT EXISTS purchases(
        id INTEGER PRIMARY KEY, 
        user_id INTEGER,
        product_name TEXT,
        price INTEGER
    )""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (1, 'Maqsadbek', 'Qurbonboyev', 15)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (2, 'Bobur', 'Jovliyev', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (3, 'Husniddin', 'Urinboyev', 15)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (4, 'Maqsadbek', 'Qoziyev', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (5, 'Ganijon', 'Norimov', 16)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (6, 'Sobirov', 'Ozodbek', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (7, 'Amirxon', 'Komuljonov', 16)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (8, 'Ibrohimjon', 'Qalandarov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (9, 'Mominjon', 'Rustamov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (10, 'Marjona', 'Setmamatova', 16)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (11, 'Maftuna', 'Ramatova', 16)""")   
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (12, 'Jurabekova', 'Ruxshona', 15)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES (13, 'Jumanazarova', 'Zuhra', 15)""")
    
    
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (1, 1, 'banan', 40000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (2, 2, 'anjir', 14000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (3, 3, 'anor', 45000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (4, 4, 'kivi', 25000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (5, 5, 'ananas', 65000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (6, 6, 'mango', 35000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (7, 7, 'Coca-cola', 19000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (8, 8, 'Xuroson', 25000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (9, 9, 'shashlik', 15000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (10, 10, 'Lavash', 35000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (11, 11, 'Pirashka', 14000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (12, 12, 'Gumma', 10000)""")
    
    cur.execute("""INSERT OR IGNORE INTO purchases(id, user_id, product_name, price)
                VALUES (13, 13, 'Chuchvara', 60000)""")
    
    
    
    cur.execute("UPDATE users SET  age = 85 WHERE  id = 1")
    
    cur.execute("UPDATE users SET  age = 52 WHERE  id = 2")
    
    cur.execute("UPDATE users SET  age = 37 WHERE  id = 3")
    
    cur.execute("UPDATE users SET  age = 26 WHERE  id = 4")
    
    cur.execute("UPDATE users SET  age = 19 WHERE  id = 5")
    
    cur.execute("UPDATE users SET  age = 46 WHERE  id = 6")
    
    cur.execute("UPDATE users SET  age = 33 WHERE  id = 7")
    
    cur.execute("UPDATE users SET  age = 25 WHERE  id = 8")
    
    cur.execute("UPDATE users SET  age = 24 WHERE  id = 9")
    
    cur.execute("UPDATE users SET  age = 22 WHERE  id = 10")
    
    cur.execute("UPDATE users SET  age = 68 WHERE  id = 11")
    
    cur.execute("UPDATE users SET  age = 40 WHERE  id = 12")
    
    cur.execute("UPDATE users SET  age = 35 WHERE  id = 13")
    
    con.commit()
    
    
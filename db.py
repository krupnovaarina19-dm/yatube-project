import sqlite3

# Если в текущей директории нет файла db.sqlite - 
# он будет создан; сразу же будет создано и соединение с базой.
# Если файл существует, функция connect просто подключится к базе.
con = sqlite3.connect('films.sqlite')

# Создаём специальный объект cursor для работы с БД.
# Вся дальнейшая работа будет вестись через методы этого объекта.
cur = con.cursor()

# Готовим SQL-запросы.
# Для читаемости кода запрос обрамлён в тройные кавычки и разбит построчно.
cur.execute('''
CREATE TABLE IF NOT EXISTS directors(
    id INTEGER PRIMARY KEY,
    name TEXT,
    birthday_year INTEGER
);
''')

cur.execute('''
CREATE TABLE IF NOT EXISTS movies(
    id INTEGER PRIMARY KEY,
    name TEXT,
    type_id INTEGER,
    release_year INTEGER,
    gross INTEGER ,   
    FOREIGN KEY(type_id) REFERENCES types(id)

);
''')

cur.execute('''
CREATE TABLE IF NOT EXISTS types(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
''')

directors = [
    (1, 'Текс Эйвери', 1908), 
    (2, 'Роберт Земекис', 1952),#2z
    (3, 'Джерри Чиникей', 1912),#3 4
    (4, 'Чак Джонс', 1912), #3 1
    (5, 'Инесса Ковалевская', 1969),#5
    (6, 'Александр Роу', 1973),#6 7
    (7, 'Александр Митта', 1983),#8
    
]
movies = [
    (1, 'Весёлые мелодии', 1, 1930, 1200),
    (2, 'Кто подставил кролика Роджера', 2, 1988, 1300),
    (3, 'Безумные Мелодии Луни Тюнз', 1, 1931, 1100),
    (4, 'Розовая пантера: Контроль за вредителями', 3, 1969, 2000),
    (5, 'Бременские музыканты', 3, 1935, 2500),
    (6, 'Морозко', 2, 1959, 900),
    (7, 'Огонь, вода и медные трубы', 2, 1921, 1400),
    (8, 'Сказка странствий', 2, 1969, 1800),
]
types = [
    (1, 'Мультсериал'),
    (2, 'Фильм'),
    (3, 'Мультфильм')]

directors_movies = [
    (2, 2),
    ()


]

# cur.executemany('INSERT INTO directors VALUES(?, ?, ?);', directors)
# cur.executemany('INSERT INTO movies VALUES(?, ?, ?, ?, ?);', movies)
# cur.executemany('INSERT INTO types VALUES(?, ?);', types)


cur.execute('''
SELECT m.name, t.name FROM movies m, types t
WHERE t.name = 'Фильм' and m.type_id = t.id;
''')
for name in cur:
    print(name)


# Применяем запросы.
# Запросы, переданные в cur.execute(), не будут выполнены до тех пор,
# пока не вызван метод commit().
con.commit()
# Закрываем соединение с БД.
con.close()
import sqlite3
import settings

conn = None
cursor = None

def open_db():
    global conn, cursor
    
    conn = sqlite3.connect(settings.DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    
def close_db():
    global conn, cursor
    if cursor:
        cursor.close()
    if conn:
        conn.close()

def execute(query, params=None):
    open_db()
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    conn.commit()
    close_db()

def create_tables():
    execute(
        """
            create table if not exists categories (
                category_id integer primary key autoincrement,
                category_name text not null
            )
        """
    )

    execute(
        """
            create table if not exists users (
                user_id integer primary key autoincrement,
                name text not null,
                image TEXT,
                login TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                description_short TEXT,
                description TEXT
            )
        """
    )
    
    execute(
        """
            create table if not exists posts (
                post_id INTEGER primary key autoincrement,
                category_id integer not null,
                text TEXT NOT NULL,
                datetime DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (category_id) REFERENCES categories (category_id)
            )
        """
    )

def clear_tables():
    execute("DELETE FROM posts;")
    execute("DELETE FROM users;")
    execute("DELETE FROM categories;")
    execute("DELETE FROM sqlite_sequence WHERE name in ('posts', 'categories');")
    
def add_category(category_name):
    execute("INSERT INTO categories (category_name) VALUES (?);",
            (category_name,))
    
def get_categories():
    open_db()
    cursor.execute("SELECT * FROM categories ORDER BY category_id;")
    categories = cursor.fetchall()
    close_db()
    return categories

def get_user():
    open_db()
    cursor.execute("SELECT * FROM users LIMIT 1;")
    user = cursor.fetchone()
    close_db()
    return user

def add_user(name, image, login, password, description_short, description):
    execute(
        """
            INSERT INTO users (name, image, login, password, description_short, description)
            VALUES (?, ?, ?, ?, ?, ?);
        """,
        (name, image, login, password, description_short, description)
    )

def add_post(category_id, text, datatime=None):
    if datatime:
        execute("INSERT INTO posts (category_id, text, datetime) VALUES (?, ?, ?);", (category_id, text, datatime))
    else:
        execute("INSERT INTO posts (category_id, text) VALUES (?, ?);", 
                (category_id, text)
        )

def get_posts(category_id):
    open_db()
    cursor.execute("""
                    select posts.*, categories.category_name 
                    from posts
                    JOIN categories ON posts.category_id = categories.category_id
                    WHERE posts.category_id = ?
                    ORDER BY posts.datetime DESC;
                   """, (category_id,))
    posts = cursor.fetchall()
    close_db()
    return posts

def show_posts(category_id):
    posts = get_posts(category_id)
    if not posts:
        print("(У цій категорії немає постів)")
        return
    
    for post in posts:
        print(f"Категорія: {post['category_name']}")
        print(f"Дата: {post['datetime']}")
        print(f"Текст: {post['text']}")
        print("-" * 35)


def get_category(category_id):
    open_db()
    cursor.execute("SELECT * FROM categories WHERE category_id = ?;", 
                   (category_id,))
    category = cursor.fetchone()
    close_db()
    return category


def get_category_by_name(category_name):
    open_db()
    cursor.execute("SELECT * FROM categories WHERE category_name = ?;",
                   (category_name,))
    category = cursor.fetchone()
    close_db()
    return category


def get_post(post_id):
    open_db()
    cursor.execute("SELECT * FROM posts WHERE post_id = ?;",
                   (post_id,))
    post = cursor.fetchone()
    close_db()
    return post




if __name__ == "__main__":
    create_tables()
    clear_tables()
    
    add_category("Новини")
    add_category("Технології")
    add_category("Спорт")

    add_user("Олександр", image="avatar.png", login="admin", password="123",
            description_short="Python розробник і блогер-початківець",
            description="Привіт! Я вивчаю Python та Flask, створюю свій перший повноцінний блог."
    )
    
    add_post(1, "Сьогодні стартувала розробка нашого нового блогу!")
    add_post(2, "Вийшла нова версії Python.")
    add_post(3, "Команда здобула яскраву перемогу у фіналі.")
    
    categories = get_categories()
    for cat in categories:
        print(f"\n=== Категорія: {cat['category_name']} (ID: {cat['category_id']}) ===")
        show_posts(cat['category_id'])
        
    print("Категорія 1:", dict(get_category(1)))
    print("Категорія Новини:", dict(get_category_by_name("Новини")))
    print("Пост 1:", dict(get_post(1)))
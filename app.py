import sqlite3
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

DB_PATH = "movies.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS actors")
    cur.execute("DROP TABLE IF EXISTS movies")
    cur.execute("DROP TABLE IF EXISTS users")
    cur.execute("DROP TABLE IF EXISTS watchlist")

    cur.execute("""
    CREATE TABLE actors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE movies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        genre TEXT,
        actor_id INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT
    )
    """)

    cur.execute("""
CREATE TABLE watchlist (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    movie_id INTEGER,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(movie_id) REFERENCES movies(id)
)
""")

    # glumci
    cur.executemany("INSERT INTO actors (name) VALUES (?)", [
        ("Leonardo DiCaprio",),
        ("Brad Pitt",),
        ("Tom Hanks",)
    ])

    # filmovi
    cur.executemany("INSERT INTO movies (title, genre, actor_id) VALUES (?, ?, ?)", [
        ("Inception", "Sci-Fi", 1),
        ("Titanic", "Drama", 1),
        ("Fight Club", "Drama", 2),
        ("Forrest Gump", "Drama", 3)
    ])

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


# glumci

@app.route("/actors", methods=["GET"])
def get_actors():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT * FROM actors")
    rows = cur.fetchall()

    conn.close()

    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "name": r[1]
        })

    return jsonify(result)


@app.route("/actors", methods=["POST"])
def add_actor():
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("INSERT INTO actors (name) VALUES (?)", (data["name"],))

    conn.commit()
    conn.close()

    return jsonify({"msg": "Dodat glumac"}), 201


@app.route("/actors/<int:id>", methods=["DELETE"])
def delete_actor(id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DELETE FROM actors WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"msg": "Izbrisan glumac"}), 200


@app.route("/actors/<int:id>", methods=["PUT"])
def update_actor(id):
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("UPDATE actors SET name = ? WHERE id = ?", (data["name"], id))

    conn.commit()
    conn.close()

    return jsonify({"msg": "Izmenjen glumac"}), 200


# Filmovi

@app.route("/movies", methods=["GET"])
def get_movies():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT * FROM movies")
    rows = cur.fetchall()

    conn.close()

    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "title": r[1],
            "genre": r[2],
            "actor_id": r[3]
        })

    return jsonify(result)


@app.route("/movies", methods=["POST"])
def add_movie():
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO movies (title, genre, actor_id) VALUES (?, ?, ?)",
        (data["title"], data.get("genre"), data.get("actor_id"))
    )

    conn.commit()
    conn.close()

    return jsonify({"msg": "Dodat film"}), 201


@app.route("/movies/<int:id>", methods=["DELETE"])
def delete_movie(id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DELETE FROM movies WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"msg": "Izbrisan film"}), 200


@app.route("/movies/<int:id>", methods=["PUT"])
def update_movie(id):
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        UPDATE movies
        SET title = ?, genre = ?, actor_id = ?
        WHERE id = ?
    """, (data["title"], data.get("genre"), data.get("actor_id"), id))

    conn.commit()
    conn.close()

    return jsonify({"msg": "Izmenjen film"}), 200


# korisnici

@app.route("/users", methods=["GET"])
def get_users():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()

    conn.close()

    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "name": r[1],
            "email": r[2]
        })

    return jsonify(result)


@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (data["name"], data["email"])
    )

    conn.commit()
    conn.close()

    return jsonify({"msg": "Korisnik kreiran"}), 201


@app.route("/users/<int:id>", methods=["DELETE"])
def delete_user(id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DELETE FROM users WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"msg": "Korisnik izbrisan"}), 200


@app.route("/users/<int:id>", methods=["PUT"])
def update_user(id):
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET name = ?, email = ?
        WHERE id = ?
    """, (data["name"], data["email"], id))

    conn.commit()
    conn.close()

    return jsonify({"msg": "Korisnik izmenjen"}), 200


# watchlist

@app.route("/watchlist", methods=["GET"])
def get_watchlist():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT * FROM watchlist")
    rows = cur.fetchall()

    conn.close()

    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "user_id": r[1],
            "movie_id": r[2]
        })

    return jsonify(result)


@app.route("/watchlist", methods=["POST"])
def add_watchlist():
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO watchlist (user_id, movie_id) VALUES (?, ?)",
        (data["user_id"], data["movie_id"])
    )

    conn.commit()
    conn.close()

    return jsonify({"msg": "Dodato u watchlist-u"}), 201


@app.route("/watchlist/<int:id>", methods=["DELETE"])
def delete_watchlist(id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DELETE FROM watchlist WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"msg": "Obrisano"}), 200


@app.route("/watchlist/<int:id>", methods=["PUT"])
def update_watchlist(id):
    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        UPDATE watchlist
        SET user_id = ?, movie_id = ?
        WHERE id = ?
    """, (data["user_id"], data["movie_id"], id))

    conn.commit()
    conn.close()

    return jsonify({"msg": "Izmenjeno"}), 200


if __name__ == "__main__":
    init_db()
    app.run(debug=True)

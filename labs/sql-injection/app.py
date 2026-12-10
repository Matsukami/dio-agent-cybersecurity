import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")

    connection.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL
        )
    """)

    connection.executemany(
        "INSERT INTO users (username) VALUES (?)",
        [
            ("admin_demo",),
            ("student_demo",),
            ("guest_demo",),
        ],
    )

    connection.commit()
    return connection


def search_user(connection, username):
    # Construção intencionalmente insegura para análise educacional.
    query = "SELECT id, username FROM users WHERE username = '" + username + "'"

    return connection.execute(query).fetchall()


def main():
    connection = create_database()

    print("=== DIO Agent - Security Lab ===")
    print("Banco de dados fictício em memória.")
    print()

    try:
        username = input("Nome do usuário para consulta: ")
        result = search_user(connection, username)

        if result:
            print("Usuário encontrado:", result)
        else:
            print("Usuário não encontrado.")

    except sqlite3.Error:
        print("Erro na consulta ao banco de dados.")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
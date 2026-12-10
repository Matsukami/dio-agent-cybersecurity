import sqlite3
import unittest

from app import search_user as vulnerable_search
from app_secure import create_database
from app_secure import search_user as secure_search


class TestSecurityLab(unittest.TestCase):

    def setUp(self):
        self.connection = create_database()

        self.connection.execute(
            "INSERT INTO users (username) VALUES (?)",
            ("D'Ávila",),
        )

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_valid_user(self):
        result = secure_search(
            self.connection,
            "admin_demo",
        )

        self.assertEqual(result, [(1, "admin_demo")])

    def test_nonexistent_user(self):
        result = secure_search(
            self.connection,
            "usuario_inexistente",
        )

        self.assertEqual(result, [])

    def test_empty_input(self):
        result = secure_search(
            self.connection,
            "",
        )

        self.assertEqual(result, [])

    def test_username_with_apostrophe(self):
        result = secure_search(
            self.connection,
            "D'Ávila",
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][1], "D'Ávila")

    def test_nonexistent_name_with_apostrophe(self):
        result = secure_search(
            self.connection,
            "O'Brien",
        )

        self.assertEqual(result, [])

    def test_vulnerable_query_handles_apostrophe_incorrectly(self):
        with self.assertRaises(sqlite3.Error):
            vulnerable_search(
                self.connection,
                "D'Ávila",
            )

    def test_query_uses_parameters(self):
        class ConnectionSpy:
            def execute(self, query, parameters):
                self.query = query
                self.parameters = parameters
                return self

            def fetchall(self):
                return []

        connection = ConnectionSpy()

        secure_search(connection, "D'Ávila")

        self.assertEqual(
            connection.query,
            "SELECT id, username FROM users WHERE username = ?",
        )

        self.assertEqual(
            connection.parameters,
            ("D'Ávila",),
        )


if __name__ == "__main__":
    unittest.main()
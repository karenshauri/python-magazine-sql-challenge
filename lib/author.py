from .database_utils import get_connection

class Author:
    def __init__(self, id=None, name=None):
        self.id = id
        self.name = name

    # Create Author from database row
    @classmethod
    def new_from_db(cls, row):
        return cls(id=row["id"], name=row["name"])

    # Find author by ID
    @classmethod
    def find_by_id(cls, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM authors WHERE id = ?", (id,))
        row = cursor.fetchone()
        conn.close()
        return cls.new_from_db(row) if row else None

    # Save (insert or update)
    def save(self):
        conn = get_connection()
        cursor = conn.cursor()

        if self.id is None:
            cursor.execute("INSERT INTO authors (name) VALUES (?)", (self.name,))
            self.id = cursor.lastrowid
        else:
            cursor.execute("UPDATE authors SET name = ? WHERE id = ?", (self.name, self.id))

        conn.commit()
        conn.close()

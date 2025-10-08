from .database_utils import get_connection

class Article:
    def __init__(self, id=None, title=None, author=None, magazine=None):
        self.id = id
        self.title = title
        self.author = author  # expects an Author object
        self.magazine = magazine  # expects a Magazine object

    @classmethod
    def new_from_db(cls, row, author, magazine):
        return cls(
            id=row["id"],
            title=row["title"],
            author=author,
            magazine=magazine
        )

    @classmethod
    def find_by_id(cls, id):
        from .author import Author
        from .magazine import Magazine

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM articles WHERE id = ?", (id,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        author = Author.find_by_id(row["author_id"])
        magazine = Magazine.find_by_id(row["magazine_id"])
        return cls.new_from_db(row, author, magazine)

    def save(self):
        conn = get_connection()
        cursor = conn.cursor()

        if self.id is None:
            cursor.execute(
                "INSERT INTO articles (title, author_id, magazine_id) VALUES (?, ?, ?)",
                (self.title, self.author.id, self.magazine.id)
            )
            self.id = cursor.lastrowid
        else:
            cursor.execute(
                "UPDATE articles SET title = ?, author_id = ?, magazine_id = ? WHERE id = ?",
                (self.title, self.author.id, self.magazine.id, self.id)
            )

        conn.commit()
        conn.close()

from lib.database_utils import create_tables

if __name__ == "__main__":
    create_tables()
    print("✅ Database and tables created successfully!")


from lib.database_utils import create_tables
from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

# 1️⃣ Create database tables
create_tables()

# 2️⃣ Create new Author & Magazine
author = Author(name="Jane Doe")
author.save()

magazine = Magazine(name="Science Today", category="Science")
magazine.save()

# 3️⃣ Create new Article
article = Article(title="Quantum Discovery", author=author, magazine=magazine)
article.save()

# 4️⃣ Fetch and print from DB
found_author = Author.find_by_id(author.id)
found_mag = Magazine.find_by_id(magazine.id)
found_article = Article.find_by_id(article.id)

print("Author:", found_author.name)
print("Magazine:", found_mag.name, "-", found_mag.category)
print("Article:", found_article.title, "| Author:", found_article.author.name, "| Magazine:", found_article.magazine.name)

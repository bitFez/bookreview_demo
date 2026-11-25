import random
from django.core.management.base import BaseCommand
from books.models import Book, Author, Genre, Edition

class Command(BaseCommand):
    help = "Populates the database with initial book data"

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding data...")

        # 1. Create Genres
        genre_names = ["Fantasy", "Science Fiction", "Historical Fiction", "Biography", "Mystery", "Thriller", "Romance", "Philosophy"]
        genres = {name: Genre.objects.get_or_create(name=name) for name in genre_names}

        # 2. Define the data (Title, Author Name, Fiction Boolean, Pages, Genre List)
        books_data = [
            ("The Way of Kings", "Brandon Sanderson", True, 1007, ["Fantasy"],
            "On a storm-swept world, a surgeon, a soldier, and a scholar face the beginnings of a devastating conflict."),
            ("Words of Radiance", "Brandon Sanderson", True, 1088, ["Fantasy"],
            "As war and ancient powers threaten the Shattered Plains, Shallan and Kaladin confront secrets and new responsibilities."),
            ("The Nightingale", "Kristin Hannah", True, 448, ["Historical Fiction", "Romance"],
            "During World War II in occupied France, two sisters take very different paths as they struggle to survive and resist."),
            ("Just Mercy", "Bryan Stevenson", False, 336, ["Biography"],
            "Lawyer Bryan Stevenson recounts his work challenging unfair convictions and seeking justice for people on death row."),
            ("Harry Potter and the Deathly Hallows", "J.K. Rowling", True, 607, ["Fantasy", "Mystery"],
            "Harry, Ron, and Hermione search for the objects that may help defeat Voldemort, while the wizarding world falls under his control."),
            ("Pride and Prejudice", "Jane Austen", True, 279, ["Romance", "Classics"],
            "Elizabeth Bennet navigates family pressures and her changing impressions of the reserved Mr. Darcy."),
            ("Don Quixote", "Miguel de Cervantes", True, 1000, ["Fantasy", "Classics"],
            "An imaginative gentleman sets out as a knight-errant, with his practical companion Sancho Panza at his side."),
            ("Moby Dick", "Herman Melville", True, 635, ["Adventure"],
            "Sailor Ishmael joins Captain Ahab's voyage, which is driven by Ahab's pursuit of a great white whale."),
            ("The Hobbit", "J.R.R. Tolkien", True, 310, ["Fantasy"],
            "Bilbo Baggins leaves home on a journey with a company of dwarves seeking to reclaim their treasure from a dragon."),
            ("The Lord of the Rings", "J.R.R. Tolkien", True, 1178, ["Fantasy"],
            "A hobbit and his companions undertake a perilous journey to destroy a powerful ring and prevent a dark lord's return."),
            ("Sapiens", "Yuval Noah Harari", False, 443, ["Philosophy", "Biography"],
            "A broad account of human history, exploring how societies, beliefs, and institutions have changed over time."),
            ("Educated", "Tara Westover", False, 334, ["Biography"],
            "Tara Westover describes her isolated childhood and the education that led her to re-examine her family and past."),
            ("The Great Gatsby", "F. Scott Fitzgerald", True, 180, ["Classics"],
            "Through narrator Nick Carraway, a wealthy Long Island social scene unfolds around the mysterious Jay Gatsby."),
            ("1984", "George Orwell", True, 328, ["Science Fiction", "Dystopian"],
            "In a tightly controlled state, Winston Smith quietly questions the government that monitors and shapes daily life."),
            ("Brave New World", "Aldous Huxley", True, 268, ["Science Fiction"],
            "In a technologically managed society, Bernard and John encounter the costs of a world built around conformity."),
            ("The Martian", "Andy Weir", True, 369, ["Science Fiction"],
            "Stranded alone on Mars, astronaut Mark Watney uses ingenuity and scientific problem-solving to try to survive."),
            ("Project Hail Mary", "Andy Weir", True, 476, ["Science Fiction"],
            "An astronaut wakes alone aboard a spacecraft and must piece together his mission to avert a threat to Earth."),
            ("Circe", "Madeline Miller", True, 393, ["Fantasy", "Mythology"],
            "The Greek mythological figure Circe discovers her powers and forges an independent life among gods and mortals."),
            ("The Song of Achilles", "Madeline Miller", True, 378, ["Fantasy", "Romance"],
            "Patroclus recounts his bond with Achilles, from their youth to the events surrounding the Trojan War."),
            ("Atomic Habits", "James Clear", False, 320, ["Self-Help"],
            "A practical guide to building routines by making small behavioral changes and shaping the environment around them."),
            ("Thinking, Fast and Slow", "Daniel Kahneman", False, 499, ["Psychology"],
            "Daniel Kahneman explores two broad modes of thinking and how they influence judgment and decision-making."),
            ("The Alchemist", "Paulo Coelho", True, 208, ["Fantasy"],
            "A young shepherd travels from Spain toward Egypt in search of treasure and a deeper understanding of his purpose."),
            ("Gone Girl", "Gillian Flynn", True, 422, ["Thriller", "Mystery"],
            "When Amy disappears, her husband Nick becomes the focus of suspicion as competing accounts complicate the case."),
            ("The Da Vinci Code", "Dan Brown", True, 454, ["Thriller", "Mystery"],
            "A scholar and a cryptologist follow clues hidden in art and history while investigating a murder in Paris."),
            ("Crime and Punishment", "Fyodor Dostoevsky", True, 671, ["Classics"],
            "A former student in St. Petersburg struggles with guilt and the consequences of a crime he has committed."),
            ("The Brothers Karamazov", "Fyodor Dostoevsky", True, 796, ["Classics"],
            "The troubled Karamazov family becomes the center of a murder case and questions about faith, responsibility, and morality."),
            ("The Silent Patient", "Alex Michaelides", True, 336, ["Thriller", "Mystery"],
            "A therapist works to understand why a painter stopped speaking after her husband was killed."),
            ("Becoming", "Michelle Obama", False, 448, ["Biography"],
            "Michelle Obama reflects on her childhood, career, family life, and years in public service."),
            ("The Seven Husbands of Evelyn Hugo", "Taylor Jenkins Reid", True, 400, ["Historical Fiction", "Romance"],
            "A reclusive film star tells a journalist the story of her career, relationships, and carefully guarded past."),
            ("Where the Crawdads Sing", "Delia Owens", True, 384, ["Mystery", "Historical Fiction"],
            "A young woman raised in the coastal marshes becomes connected to a local murder investigation."),
        ]


        for title, author_name, is_fiction, pages, genre_list, synopsis in books_data:
            # Get or create author
            author, _ = Author.objects.get_or_create(name=author_name)
            
            # Create book
            book = Book.objects.create(
                title=title,
                fiction=is_fiction,
                pages=pages,
                description=synopsis
            )
            
            # Link Many-to-Many
            book.author.add(author)
            for g_name in genre_list:
                genre_obj, _ = Genre.objects.get_or_create(name=g_name)
                book.genre.add(genre_obj)

            # 3. Create a default Edition for every book
            Edition.objects.create(
                book=book,
                format=Edition.Format.PAPERBACK,
                publisher="Generic Publishing House",
                language="English"
            )

        self.stdout.write(self.style.SUCCESS(f"Successfully seeded 30 books!"))

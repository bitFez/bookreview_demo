from django.db import models
from django.conf import settings

class Genre(models.Model):    
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name

class Author(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ManyToManyField("Author", related_name="books", blank=True)
    description = models.TextField(max_length=2000, blank=True)
    fiction = models.BooleanField(default=False) # non-fiction by default
    pages = models.PositiveSmallIntegerField(null=True, blank=True)
    genre = models.ManyToManyField(Genre, related_name="books", blank=True)
    cover_image = models.ImageField(upload_to="book_covers/", blank=True)
    
    def __str__(self):
        if not self.pk:
            return self.title

        names = list(self.author.values_list("name", flat=True)[:3])
        author_names = ", ".join(names[:2])

        if len(names) > 2:
            author_names += ", …"

        return f"{self.title}—{author_names}" if author_names else self.title

class Edition(models.Model):
    class Format(models.TextChoices):
        HARDCOVER = "hardcover", "Hardcover"
        PAPERBACK = "paperback", "Paperback"
        EBOOK = "ebook", "E-book"
        AUDIOBOOK = "audiobook", "Audiobook"
        OTHER = "other", "Other"

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="editions")
    isbn13 = models.CharField(max_length=13, unique=True, null=True, blank=True)
    format = models.CharField(
        max_length=20, choices=Format.choices, default=Format.OTHER
    )
    publisher = models.CharField(max_length=200, blank=True)
    publication_date = models.DateField(null=True, blank=True)
    language = models.CharField(max_length=35, blank=True)

    def __str__(self):
        return f"{self.book.title} ({self.format})"

class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews",
    ) 
    edition = models.ForeignKey(
        Edition,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviews",
    )
    rating = models.PositiveSmallIntegerField()
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.book.title}-{self.user}-Rating:{self.rating}"
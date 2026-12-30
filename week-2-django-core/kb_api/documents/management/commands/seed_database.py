
import random

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = "Seed the database with sample categories, tags, and documents."

    @transaction.atomic
    def handle(self, *args, **options):

        User = get_user_model()
        authors = list(User.objects.all())

        if len(authors) < 5:
            self.stdout.write(
                self.style.ERROR(
                    "Please create at least 5 users before running this command."
                )
            )
            return

        # Create categories
        category_names = [
            "Programming",
            "Web Development",
            "Database",
            "Artificial Intelligence",
            "Software Engineering",
        ]

        categories = [
            Category.objects.get_or_create(name=name)[0]
            for name in category_names
        ]

        # Create tags
        tag_names = [
            "Python",
            "Django",
            "JavaScript",
            "React",
            "PostgreSQL",
            "Backend",
            "Frontend",
            "API",
            "Testing",
            "Tutorial",
        ]

        tags = [
            Tag.objects.get_or_create(name=name)[0]
            for name in tag_names
        ]

        # Create documents
        documents = []

        for i in range(1, 1001):
            documents.append(
                Document(
                    title=f"Sample Document {i}",
                    slug=f"sample-document-{i}",
                    body=f"This is the content of sample document {i}.",
                    author=random.choice(authors),
                    category=random.choice(categories),
                    is_published=random.choice([True, False]),
                    views=random.randint(0, 500),
                )
            )

        Document.objects.bulk_create(documents)

        # Assign random tags to the documents
        created_documents = Document.objects.filter(
            slug__in=[doc.slug for doc in documents]
        )

        for document in created_documents:
            document.tags.set(random.sample(tags, k=random.randint(1, 3)))

        self.stdout.write(
            self.style.SUCCESS(
                "Database seeded successfully with 5 categories, 10 tags, and 1000 documents."
            )
        )

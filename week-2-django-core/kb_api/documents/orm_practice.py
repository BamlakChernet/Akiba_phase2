
from django.db.models import Q, F, Count, Avg
from documents.models import Document, Category

all_documents = Document.objects.all()
published_documents = Document.objects.filter(is_published=True)
unpublished_documents = Document.objects.filter(is_published=False)
django_documents = Document.objects.filter(title__icontains="Django")
latest_documents = Document.objects.order_by("-created_at")[:10]
popular_documents = Document.objects.filter(views__gt=100)
category_documents = Document.objects.filter(category__name="Programming")
unviewed_documents = Document.objects.filter(views=0)

published_count = published_documents.count()

categories_with_many_documents = Category.objects.annotate(
    document_count=Count("documents")
).filter(document_count__gt=5)

django_related_documents = Document.objects.filter(
    Q(title__icontains="Django") | Q(body__icontains="Django")
)

document_statistics = Document.objects.aggregate(
    total_documents=Count("id"),
    average_views=Avg("views")
)

category_statistics = Category.objects.annotate(
    total_documents=Count("documents")
)
Document.objects.update(views=F("views") + 1)
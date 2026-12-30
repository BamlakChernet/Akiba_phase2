from django.http import HttpResponse
from django.db import connection
from .models import Document
from django.db import reset_queries


def document_list_unoptimized(request):
    reset_queries()
    documents = Document.objects.all()

    for document in documents:
        document.author.username
        document.category
        list(document.tags.all())

    query_count = len(connection.queries)
    return HttpResponse(
    f"<html><body>Queries: {query_count}</body></html>"
)

   


def document_list_optimized(request):
    reset_queries()
    documents = Document.objects.select_related(
        'author', 'category'
    ).prefetch_related('tags')

    for document in documents:
        document.author.username
        document.category
        list(document.tags.all())

    query_count = len(connection.queries)

    return HttpResponse(
    f"<html><body>Queries: {query_count}</body></html>"
)
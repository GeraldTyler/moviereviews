from django.contrib import admin
from .models import Movie, Review

'Groups and Users are included by default'
admin.site.register(Movie)
admin.site.register(Review)

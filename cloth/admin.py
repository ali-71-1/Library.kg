from django.contrib import admin
from .models import Buyer, Cloth, TagNumber, Comment

admin.site.register(Buyer)
admin.site.register(Cloth)
admin.site.register(TagNumber)
admin.site.register(Comment)
from django.contrib import admin
from .models import Categoria
from .models import Etiqueta

# Register your models here.
admin.site.register(Categoria)
admin.site.register(Etiqueta)

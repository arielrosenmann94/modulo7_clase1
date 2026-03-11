from django.contrib import admin
from .models import Categoria, Alergeno, Ingrediente, Plato

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

@admin.register(Alergeno)
class AlergenoAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible', 'categoria')
    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

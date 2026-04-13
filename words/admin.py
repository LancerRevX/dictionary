from django.contrib import admin

from words.models import Definition, Example, Word


class DefinitionInline(admin.TabularInline):
    model = Definition


class ExampleInline(admin.TabularInline):
    model = Example


@admin.register(Definition)
class DefinitionAdmin(admin.ModelAdmin):
    inlines = [ExampleInline]


@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    inlines = [DefinitionInline]

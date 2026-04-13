from django.db.models import TextField
from django.forms import Form


class SearchForm(Form):
    query = TextField()

from django.db.models import CASCADE, BooleanField, CharField, ForeignKey, Model, TextChoices
from django.utils.translation import gettext as _


class PartOfSpeech(TextChoices):
    ADJ = 'adj', _('adjective')
    NOUN = 'noun', _('noun')


class Word(Model):
    spelling = CharField(verbose_name=_('spelling'))
    pronunciation = CharField(verbose_name=_('pronunciation'))
    part_of_speech = CharField(verbose_name=_('part of speech'), choices=PartOfSpeech)
    is_formal = BooleanField(verbose_name=_('is formal'), default=False)

    def __str__(self) -> str:
        return f'{self.spelling} ({self.part_of_speech})'

class Definition(Model):
    word = ForeignKey(Word, on_delete=CASCADE, related_name='definitions')
    template = CharField(verbose_name=_('template'), default=r'{}')
    text = CharField(verbose_name=_('text'))
    source = CharField(verbose_name=_('source'))

    def __str__(self) -> str:
        return self.template.format(self.word.spelling)

class Example(Model):
    definition = ForeignKey(Definition, on_delete=CASCADE, related_name='examples')
    text = CharField(verbose_name=_('text'))
    source = CharField(verbose_name=_('source'))
from abc import ABC

class Field(ABC):
    field_type = None

    def __init__(self, max_length=225, unique=None):
        self.max_length = max_length
        self.unique = 'UNIQUE' if unique else ''

    def __repr__(self):
        if self.field_type == 'VARCHAR':
            return f"VARCHAR({self.max_length}) {self.unique}".strip()
        return f"{self.field_type} {self.unique}".strip()


class CharField(Field):
    field_type = 'VARCHAR'


class TextField(Field):
    field_type = 'TEXT'


class IntegerField(Field):
    field_type = 'INTEGER'


class FloatField(Field):
    field_type = 'REAL'


class BooleanField(Field):
    field_type = 'INTEGER'


class DateTimeField(Field):
    field_type = 'TIMESTAMP'

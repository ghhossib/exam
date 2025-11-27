from peewee import *
from Models.Base import Base
from Connection.Connection import connect

class Task(Base):
    id = PrimaryKeyField()
    task = TextField()
    completed = BooleanField(default=False)

    class Meta:
        table_name = 'tasks'

if __name__ == "__main__":
    print(connect().create_tables([Task]))
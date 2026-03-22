from peewee import *

db = SqliteDatabase('notifications.db')

class BaseModel(Model):
    class Meta:
        database = db


class DBContact(BaseModel):
    contact_id = CharField(unique=True,primary_key=True)
    name = CharField()
    surname = CharField()
    email = CharField()
    phone = CharField()

class DBNotificationText(BaseModel):
    text_id = CharField(unique=True,primary_key=True)
    text = TextField()
    title = CharField()

class DBNotification(BaseModel):
    contact = ForeignKeyField(DBContact)
    notification_id = CharField(unique=True,primary_key=True)
    text = ForeignKeyField(DBNotificationText)
    communication_method = CharField()
    time = DateField()
    completed = BooleanField()


def create_tables():
    with db:
        db.create_tables([DBContact,DBNotification,DBNotificationText])
create_tables()
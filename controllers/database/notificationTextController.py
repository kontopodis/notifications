from models.notificationText import NotificationText
from controllers.database.db_models import DBNotificationText


class NotificationTextController:
    def __init__(self, notification_text):
        # You can initialize any data structure here if needed
        if isinstance(notification_text, NotificationText):
            self.notification_text = notification_text
        else:
            raise Exception("The object is not a NotificationText")

    def insert(self):
        """
        Insert a new notification text.
        """

        to_insert = DBNotificationText()
        return to_insert.create(text_id=self.notification_text.text_id, text=self.notification_text.text,title= self.notification_text.title)

    def delete(self):
        """
        Delete a notification by its ID.
        """

        to_delete = DBNotificationText.get(DBNotificationText.text_id == self.notification_text.text_id)
        return to_delete.delete_instance()

    def update(self):
        """
        Update an existing notification text.
        """

        to_update = DBNotificationText.get(DBNotificationText.text_id == self.notification_text.text_id)
        print('update: ',to_update.title, to_update.text)
        if isinstance(to_update, DBNotificationText):
            to_update.text_id = self.notification_text.text_id
            to_update.text = self.notification_text.text
            to_update.title = self.notification_text.title
            to_update.save()


    def findOne(self):
        """
        Find and return a single notification by its ID.
        """
        find = DBNotificationText.get(DBNotificationText.text_id == self.notification_text.text_id)
        return NotificationText(
            text_id = find.text_id,
            title=find.title,
            text=find.text
        )

    def findAll(self):
        """
        Return all notifications.
        """
        find = DBNotificationText.select().dicts()
        array = []
        for f in find:
            new = NotificationText(
                text_id=f['text_id'],
                title=f['title'],
                text=f['text']
            )
            array.append(new)
        return array
import datetime
from models.contact import Contact
from models.notificationText import NotificationText

class Notification:
    def __init__(self, contact=Contact() , notification_id='', communication_method='', text=NotificationText(), time = datetime.date.today(), completed=False):

        if isinstance(contact, Contact) and isinstance(notification_id, str) and isinstance(communication_method, str) and isinstance(
                text, NotificationText) and isinstance(time, datetime.date) and isinstance(completed, bool):
            self.contact = contact
            self.notification_id = notification_id
            self.time = time
            self.communication_method = communication_method
            self.text = text
            self.completed = completed
        else:
            raise Exception(contact.details(),notification_id,text.details(),time,communication_method,completed)

    def details(self):
        return {
            'contact': self.contact.details(),
            'notification_id': self.notification_id,
            'communication_method': self.communication_method,
            'text':self.text.details(),
            'time': self.time,
            'completed': self.completed
        }

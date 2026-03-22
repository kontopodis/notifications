import logging
from typing import List, Optional

from controllers.database.db_models import (
    DBNotification,
    DBContact,
    DBNotificationText
)

from models.notification import Notification
from models.contact import Contact
from models.notificationText import NotificationText


logger = logging.getLogger(__name__)


class NotificationController:
    """
    Controller responsible for CRUD operations and queries
    for Notification objects.
    """

    def __init__(self, notification: Optional[Notification] = None):

        if notification is not None and not isinstance(notification, Notification):
            raise TypeError("notification must be a Notification instance or None")

        self.notification = notification

    # =========================
    # PRIVATE HELPERS
    # =========================

    def _convert_db_to_model(self, db_notification: DBNotification) -> Notification:
        """
        Converts DBNotification object into Notification model
        """

        contact_model = Contact(
            contact_id=db_notification.contact.contact_id,
            name=db_notification.contact.name,
            surname=db_notification.contact.surname,
            email=db_notification.contact.email,
            phone=db_notification.contact.phone
        )

        text_model = NotificationText(
            text_id=db_notification.text.text_id,
            title=db_notification.text.title,
            text=db_notification.text.text
        )

        return Notification(
            contact=contact_model,
            notification_id=db_notification.notification_id,
            text=text_model,
            communication_method=db_notification.communication_method,
            time=db_notification.time,
            completed=db_notification.completed
        )

    def _get_db_contact(self) -> DBContact:
        return DBContact.get(
            DBContact.contact_id == self.notification.contact.contact_id
        )

    def _get_db_text(self) -> DBNotificationText:
        return DBNotificationText.get(
            DBNotificationText.text_id == self.notification.text.text_id
        )

    def _get_db_notification(self) -> DBNotification:
        return DBNotification.get(
            DBNotification.notification_id == self.notification.notification_id
        )

    def _base_query(self):
        """
        Base query with joins to prevent N+1 problem
        """
        return (
            DBNotification
            .select(DBNotification, DBContact, DBNotificationText)
            .join(DBContact)
            .switch(DBNotification)
            .join(DBNotificationText)
        )

    # =========================
    # CRUD OPERATIONS
    # =========================

    def add(self) -> DBNotification:
        """
        Adds notification to database
        """

        if not self.notification:
            raise ValueError("Notification is required")

        logger.debug(f"Adding notification {self.notification.notification_id}")

        return DBNotification.create(
            notification_id=self.notification.notification_id,
            contact=self._get_db_contact(),
            text=self._get_db_text(),
            communication_method=self.notification.communication_method,
            time=self.notification.time,
            completed=self.notification.completed
        )

    def delete(self) -> int:
        """
        Deletes notification from database
        Returns number of deleted rows
        """

        if not self.notification:
            raise ValueError("Notification is required")

        logger.debug(f"Deleting notification {self.notification.notification_id}")

        return (
            DBNotification
            .delete()
            .where(DBNotification.notification_id == self.notification.notification_id)
            .execute()
        )

    def update(self) -> bool:
        """
        Updates existing notification
        """

        if not self.notification:
            raise ValueError("Notification is required")

        logger.debug(f"Updating notification {self.notification.notification_id}")

        db_notification = self._get_db_notification()

        db_notification.contact = self._get_db_contact()
        db_notification.text = self._get_db_text()
        db_notification.communication_method = self.notification.communication_method
        db_notification.completed = self.notification.completed
        db_notification.time = self.notification.time

        db_notification.save()

        return True

    # =========================
    # QUERY OPERATIONS
    # =========================

    def find_all(self) -> List[Notification]:
        """
        Returns all notifications
        """

        logger.debug("Fetching all notifications")

        query = self._base_query()

        return [self._convert_db_to_model(n) for n in query]

    def find_completed(self) -> List[Notification]:
        """
        Returns completed notifications
        """

        logger.debug("Fetching completed notifications")

        query = self._base_query().where(DBNotification.completed == True)

        return [self._convert_db_to_model(n) for n in query]

    def find_not_completed(self) -> List[Notification]:
        """
        Returns not completed notifications
        """

        logger.debug("Fetching not completed notifications")

        query = self._base_query().where(DBNotification.completed == False)

        return [self._convert_db_to_model(n) for n in query]

    def find_by_id(self, notification_id: str) -> Optional[Notification]:
        """
        Finds notification by ID
        """

        logger.debug(f"Fetching notification {notification_id}")

        try:
            db_notification = self._base_query().where(
                DBNotification.notification_id == notification_id
            ).get()

            return self._convert_db_to_model(db_notification)

        except DBNotification.DoesNotExist:
            return None

    def clear_notifications_per_contact(self, contact: Contact) -> int:
        """
        Deletes all notifications for a specific contact
        Returns number of deleted rows
        """

        logger.debug(f"Clearing notifications for contact {contact.contact_id}")

        return (
            DBNotification
            .delete()
            .where(DBNotification.contact == contact.contact_id)
            .execute()
        )
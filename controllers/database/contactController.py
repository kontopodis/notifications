from controllers.database.db_models import DBContact, DBNotification  # Importing database models
from models.contact import Contact  # Importing custom contact model


class ContactController:
    def __init__(self, contact):
        """
        Initializes a new instance of ContactController.

        Args:
        contact (Contact): An instance of the Contact class. If not a Contact instance, raises an exception.
        """
        if isinstance(contact, Contact):
            self.contact = contact
        else:
            raise Exception('The object is not a Contact instance')

    def add(self):
        """
        Adds a new contact to the database.

        Returns:
        any: The result of calling create() on DBContact with appropriate fields from self.contact.
        """
        print('adding')
        con = DBContact()
        return con.create(contact_id=self.contact.contact_id,
                          name=self.contact.name,
                          surname=self.contact.surname,
                          phone=self.contact.phone,
                          email=self.contact.email)

    def delete(self):
        """
        Deletes a contact from the database based on its ID.

        Returns:
        any: The result of calling delete_instance() on DBContact instance.
        """
        contact_to_delete = DBContact.get(DBContact.contact_id == self.contact.contact_id)
        return contact_to_delete.delete_instance()

    def update(self):
        """
        Updates an existing contact in the database.

        Raises:
        Exception: If the object to be updated is not an instance of DBContact.
        """
        contact_to_update = DBContact.get(DBContact.contact_id == self.contact.contact_id)
        if isinstance(contact_to_update, DBContact):
            contact_to_update.name = self.contact.name
            contact_to_update.surname = self.contact.surname
            contact_to_update.phone = self.contact.phone
            contact_to_update.email = self.contact.email
            contact_to_update.save()
        else:
            raise Exception('The contact object is not a DBContact instance')

    def findAll(self):
        """
        Retrieves all contacts from the database and converts them into Contact objects.

        Returns:
        list: A list of Contact objects.
        """
        contacts = DBContact.select().dicts()  # Fetching all records as dictionaries
        contacts_array = []
        for c in contacts:
            new_con = Contact(contact_id=c['contact_id'],
                              name=c['name'],
                              surname=c['surname'],
                              phone=c['phone'],
                              email=c['email'])
            contacts_array.append(new_con)
        return contacts_array

    def findOne(self):
        """
        Retrieves a single contact from the database based on its ID.

        Returns:
        Contact: A Contact object representing the retrieved contact.
        """
        select = DBContact.get(DBContact.contact_id == self.contact.contact_id)
        print(select.email)  # Printing the email of the selected contact
        return Contact(contact_id=select.contact_id,
                       name=select.name,
                       surname=select.surname,
                       email=select.email,
                       phone=select.phone)
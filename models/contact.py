class Contact:
    def __init__(self, contact_id='', name='', surname='', phone='', email=''):

        if isinstance(contact_id, str) and isinstance(name, str) and isinstance(surname, str) and isinstance(phone,
                                                                                                             str) and isinstance(
            email, str):
            self.contact_id = contact_id
            self.name = name
            self.surname = surname
            self.phone = phone
            self.email = email
        else:
            raise Exception("Could not create instance of Contact")

    def details(self):
        return {
            'id': self.contact_id,
            'name': self.name,
            'surname': self.surname,
            'phone': self.phone,
            'email': self.email
        }

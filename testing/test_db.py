from controllers.database.contactController import ContactController
from controllers.database.db_models import DBContact, DBNotification, create_tables
from models.contact import Contact
from models.notification import Notification
import uuid

## Tests
create_tables()
class DBTest:
    def __init__(self):

        con = Contact(str(uuid.uuid4()),'manos','kontopodis','6934242594','kontopodis.em@gmail.com')
        controller = ContactController(con)
        print(controller.add())
        q  = controller.findAll()
        for i in q:
            print(i)

        for i in q:
            con = Contact(contact_id=i['contact_id'],name=i['name'],surname=i['surname'],phone=i['phone'],email=i['email'])
            con_to_del = ContactController(con)
            con_to_del.delete()
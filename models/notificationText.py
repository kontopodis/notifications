class NotificationText:
    def __init__(self, text_id='', text='', title=''):

        if isinstance(text_id, str) and isinstance(text, str) and isinstance(title,str):
            self.text_id = text_id
            self.text = text
            self.title = title
                        
        else:
            raise Exception("Could not create instance of NotificationText")

    def details(self):
        return {
            'text_id': self.text_id,
            'text': self.text,
            'title':self.title
            
            
        }

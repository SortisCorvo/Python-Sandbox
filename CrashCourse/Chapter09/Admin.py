import User

class privileges:
    def __init__ (self):
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_pribileges (self):
            print ("The administrator's permissions include:")
            for privilege in self.privileges:
                print (f"{privilege} ")

class Admin (User.User):
    def __init__ (self, first_name, last_name, password):
        super ().__init__ (first_name, last_name, password)
        self.privileges = privileges ()
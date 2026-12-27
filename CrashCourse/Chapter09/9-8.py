class User:
    def __init__ (self, first_name, last_name, password):
        self.first_name = first_name
        self.last_name = last_name
        self.password = password
        self.login_attempts = 0

    def describe_user (self):
        self.fullname = self.first_name + " " + self.last_name
        print (f"Full name of user: {self.fullname}")
        print (f"Password: {self.password}\n")

    def greet_user (self, greeting):
        self.greeting = greeting
        print (self.greeting)
        print ('\n')

    def increment_login_attempts (self):
        self.login_attempts += 1

    def reset_login_attempts (self):
        self.login_attempts = 0

class privileges:
    def __init__ (self):
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_pribileges (self):
            print ("The administrator's permissions include:")
            for privilege in self.privileges:
                print (f"{privilege} ")

class Admin (User):
    def __init__ (self, first_name, last_name, password):
        super ().__init__ (first_name, last_name, password)
        self.privileges = privileges ()



Admin = Admin ('John', 'Tom', '1234')
Admin.privileges.show_pribileges ()

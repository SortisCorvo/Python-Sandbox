class User:

    def __init__ (self, first_name, last_name, password):
        self.first_name = first_name
        self.last_name = last_name
        self.password = password

    def describe_user (self):
        print (f"Full name of user: {self.first_name} {self.last_name}")
        print (f"Password: {self.password}\n")

    def greet_user (self, greeting):
        self.greeting = greeting
        print (self.greeting)
        print ('\n')

Jack = User ('Jack', 'Tom', '123456789')
Jack.describe_user ()
Jack.greet_user ("Hello!")
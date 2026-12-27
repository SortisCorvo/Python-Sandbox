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

Jack = User ('Jack', 'Tom', '123456789')

Jack.describe_user ()

Jack.greet_user ("Hello!")

for a in range (10):
    Jack.increment_login_attempts ()
    print (f"This is the {Jack.fullname}'s {Jack.login_attempts}th login.")

Jack.reset_login_attempts ()

print (f"\nThe login information has been reset, and this is now {Jack.login_attempts}th login.")
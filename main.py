class Talaba:
    """Talaba nomli kalass yaratamiz"""
    def __init__(self, ism, familya, t_yil):
        """Talaba xususiyatlari"""
        self.ism = ism
        self.familya = familya
        self.t_yil = t_yil
    def get_name(self):
        """Talabaning ismini qaytaruvchi metod"""
        return self.ism
    def get_lastname(self):
        """Talabaning familyasini qaytaruvchi metod"""
        return self.familya
    def get_fullname(self):
        """Talabaning ism va familyasini qaytaruvchi metod"""
        return f"{self.ism} {self.familya}"
    def get_age(self, yil):
        """Talabaning yoshini qaytaruvchi metod"""
        return yil - self.t_yil
    def tanishtir(self):
        """Talaba haqida ma'lumot"""
        
        print(f"{self.ism} {self.familya}, {self.t_yil}-yilda tug'ilgan")

        
talaba1 = Talaba("Ali", "Valiyev", 2000)
talaba2 = Talaba ("Mavjudabonu", "Komilova", 2011)
talaba3 = Talaba ("Shoxrux", "Sultonov", 2005)
talaba4 = Talaba ("Sumire", "fuji", 2011)
talaba5 = Talaba ("Ren", "fuji", 2007)

talaba4.tanishtir()
talaba5.tanishtir()
talaba1.tanishtir()
talaba2.tanishtir()
talaba3.tanishtir()

print(talaba4.get_age(2026))

# Amaliyot
class User:
    """User nomli klass yaratamiz"""
    def __int__ (self, username, email, password):
        """User xususiyatlari"""
        self.username = username
        self.email = email
        self.password = password
    def get_username(self):
        """Userning username ni qaytaruvchi metodi"""
        return self.username
    def get_email(self):
        """Userning email ni qaytaruvchi metodi"""
        return self.email
    def get_password(self):
        return self.password
    def tanishtir(self):
        """User haqida ma'lumot"""
        print(f"Username: {self.username}, Email: {self.email}, Password: {self.password}")


user1 = User ("sumire", "sumire@gmail.com", "123456")
user2 = User ("ren", "ren@gmail.com", "654321")
user3 = User ("Mavjudabonu", "mavjudabonu@gmail.com", "987654")
        
user1.tanishtir()
user2.tanishtir()
user3.tanishtir()



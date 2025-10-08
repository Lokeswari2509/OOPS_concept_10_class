# 1. Online Banking System
class Account:
    bank_name = "Global Bank"  # class variable

    def __init__(self, account_holder):
        print("from __init__")
        self.account_holder = account_holder
        self._account_type = "General"
        self.__balance = 0.0  # private balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited {amount}. New balance: {self.__balance}"
        return "Invalid deposit amount"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdraw amount"
        if amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew {amount}. New balance: {self.__balance}"
        return "Insufficient funds"

    def get_balance(self):
        return self.__balance

    def inst_meth(self):
        return (f"Instance vars: {self.account_holder} {self._account_type}\n"
                f"Instance method get_balance: {self.get_balance()}\n"
                f"class var: {self.bank_name} {Account.bank_name}\n"
                f"class meth: {self.class_meth()} {Account.class_meth()}\n"
                f"static meth: {self.stat_meth()}\n"
                f"property decor: {self.prop_balance}\n"
                f"protected var: {self._account_type}\n"
                f"private var: {self.__balance}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    @classmethod
    def class_meth(cls):
        return f"Bank: {cls.bank_name}"

    @staticmethod
    def stat_meth():
        return "Banking is regulated"

    @property
    def prop_balance(self):
        return f"Balance (property): {self.__balance}"

    def _prot_inst_meth(self):
        return "from _prot_inst_meth"

    def __private_inst_meth(self):
        return "from __private_inst_meth"


class SavingsAccount(Account):
    savings_type = "Savings"

    def __init__(self, account_holder, interest_rate=0.03):
        print("from __init__")
        super().__init__(account_holder)
        self._interest_rate = interest_rate
        self.__account_category = "Savings Account"

    def calculate_interest(self):
        # interest on current private balance
        principal = self.get_balance()
        return principal * self._interest_rate

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"interest: {self.calculate_interest()}"

    @classmethod
    def class_meth(cls):
        return f"{cls.savings_type} - offers interest"


class CheckingAccount(Account):
    checking_type = "Checking"

    def __init__(self, account_holder, overdraft_limit=500.0):
        print("from __init__")
        super().__init__(account_holder)
        self._overdraft_limit = overdraft_limit
        self.__account_category = "Checking Account"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdraw amount"
        possible = self.get_balance() + self._overdraft_limit
        if amount <= possible:
            # allow overdraft (note: need to access private __balance via methods)
            # adjust balance (we'll use a protected helper)
            self._apply_withdraw(amount)
            return f"Withdrew {amount}. New balance: {self.get_balance()}"
        return "Exceeded overdraft limit"

    def _apply_withdraw(self, amount):
        # internal method to change private balance (uses Account.deposit/withdraw pattern)
        # We need to directly modify private balance: use name mangling
        self._Account__balance -= amount

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"overdraft_limit: {self._overdraft_limit}"

    @classmethod
    def class_meth(cls):
        return f"{cls.checking_type} - overdraft available"
    
obj = Account("loki")
print(obj.inst_meth())


# 2. Library Management System
class Book:
    library_name = "City Library"

    def __init__(self, title, author):
        print("from __init__")
        self.title = title
        self.author = author
        self._shelf = "A1"
        self.__borrowed = False

    def display_info(self):
        return f"'{self.title}' by {self.author}"

    def inst_meth(self):
        return (f"Instance vars: {self.title} {self.author}\n"
                f"Instance method: {self.display_info()}\n"
                f"class var: {self.library_name} {Book.library_name}\n"
                f"class meth: {self.class_meth()} {Book.class_meth()}\n"
                f"static meth: {self.stat_meth()}\n"
                f"property borrowed: {self.prop_borrowed}\n"
                f"protected var: {self._shelf}\n"
                f"private var: {self.__borrowed}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    @classmethod
    def class_meth(cls):
        return "Library books available"

    @staticmethod
    def stat_meth():
        return "Return books within due date"

    @property
    def prop_borrowed(self):
        return f"Borrowed: {self.__borrowed}"

    def _prot_inst_meth(self):
        return "from _prot_inst_meth in Book"

    def __private_inst_meth(self):
        return "from __private_inst_meth in Book"


class User:
    system = "Library System"

    def __init__(self, name, max_books=2):
        print("from __init__")
        self.name = name
        self._borrowed_books = []
        self.__max_books = max_books

    def borrow_book(self, book: Book):
        if len(self._borrowed_books) < self.__max_books and not getattr(book, f"_Book__borrowed"):
            self._borrowed_books.append(book)
            # mark book as borrowed (name mangling to access private)
            book._Book__borrowed = True
            return f"{self.name} borrowed {book.title}"
        return "Cannot borrow book: limit reached or already borrowed"

    def return_book(self, book: Book):
        if book in self._borrowed_books:
            self._borrowed_books.remove(book)
            book._Book__borrowed = False
            return f"{self.name} returned {book.title}"
        return "Book not found in borrowed list"

    def get_borrowed_count(self):
        return len(self._borrowed_books)

    def inst_meth(self):
        titles = [b.title for b in self._borrowed_books]
        return (f"User: {self.name}\n"
                f"Borrowed: {titles}\n"
                f"Max books (private): {self.__max_books}\n"
                f"protected list: {self._borrowed_books}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "User protected method"

    def __private_inst_meth(self):
        return "User private method"


class Student(User):
    def __init__(self, name):
        print("from __init__")
        super().__init__(name, max_books=3)

    def borrow_book(self, book: Book):
        # override to reflect student-specific behavior
        return super().borrow_book(book)

    @classmethod
    def class_meth(cls):
        return "Student can borrow up to 3 books"


class Faculty(User):
    def __init__(self, name):
        print("from __init__")
        super().__init__(name, max_books=5)

    def borrow_book(self, book: Book):
        return super().borrow_book(book)

    @classmethod
    def class_meth(cls):
        return "Faculty can borrow up to 5 books"

obj = Book("Wings to fly", "Abdul kalam")
print(obj.inst_meth())
# 3. Online Shopping Cart
class Item:
    store = "Online Store"

    def __init__(self, name, price):
        print("from __init__")
        self.name = name
        self.price = price
        self._sku = "SKU001"
        self.__internal_code = "IC1001"

    def get_price(self):
        return self.price

    def inst_meth(self):
        return (f"Item: {self.name} Price: {self.price}\n"
                f"class var: {Item.store}\n"
                f"protected var: {self._sku}\n"
                f"private var: {self.__internal_code}\n")


class Discount:
    def apply_discount(self, total):
        raise NotImplementedError("Override in subclass")


class PercentageDiscount(Discount):
    def __init__(self, percent):
        self._percent = percent

    def apply_discount(self, total):
        return total * (1 - self._percent / 100)


class FixedDiscount(Discount):
    def __init__(self, amount):
        self._amount = amount

    def apply_discount(self, total):
        return max(0.0, total - self._amount)


class Cart:
    currency = "INR"

    def __init__(self):
        print("from __init__")
        self.items = []
        self._discount = None
        self.__checkout_done = False

    def add_item(self, item: Item):
        self.items.append(item)
        return f"Added {item.name}"

    def set_discount(self, discount: Discount):
        self._discount = discount
        return f"Discount set: {type(discount).__name__}"

    def calculate_total(self):
        total = sum(item.get_price() for item in self.items)
        if self._discount:
            total = self._discount.apply_discount(total)
        return total

    def checkout(self):
        if self.__checkout_done:
            return "Already checked out"
        total = self.calculate_total()
        self.__checkout_done = True
        return f"Checked out. Total: {total} {Cart.currency}"

    def inst_meth(self):
        names = [i.name for i in self.items]
        return (f"Items: {names}\n"
                f"class var: {Cart.currency}\n"
                f"discount: {self._discount}\n"
                f"total: {self.calculate_total()}\n"
                f"protected var: {self._discount}\n"
                f"private var checkout flag: {self.__checkout_done}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "Cart protected method"

    def __private_inst_meth(self):
        return "Cart private method"
obj = Item("paneer masala curry", "150")
print(obj.inst_meth())


# 4. Employee Management System
class Employee:
    company = "Tech Solutions"

    def __init__(self, name, salary):
        print("from __init__")
        self.name = name
        self._salary = salary
        self.__employee_id = "E1001"

    def calculate_salary(self):
        return self._salary

    def inst_meth(self):
        return (f"Employee: {self.name}\n"
                f"Salary: {self._salary}\n"
                f"company: {Employee.company}\n"
                f"calc salary: {self.calculate_salary()}\n"
                f"private id: {self.__employee_id}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    @classmethod
    def class_meth(cls):
        return f"Company: {cls.company}"

    @staticmethod
    def stat_meth():
        return "Employees follow company policies"

    def _prot_inst_meth(self):
        return "Employee protected method"

    def __private_inst_meth(self):
        return "Employee private method"


class Manager(Employee):
    role = "Manager"

    def __init__(self, name, salary, bonus):
        print("from __init__")
        super().__init__(name, salary)
        self._bonus = bonus
        self.__role_detail = "Manages team"

    def calculate_salary(self):
        return self._salary + self._bonus

    def inst_meth(self):
        base = super().inst_meth()
        return base + f" Bonus: {self._bonus} "

    @classmethod
    def class_meth(cls):
        return f"{cls.role} - handles teams"


class Developer(Employee):
    role = "Developer"

    def __init__(self, name, salary, overtime_pay=0):
        print("from __init__")
        super().__init__(name, salary)
        self._overtime_pay = overtime_pay
        self.__tech_stack = "Python"

    def calculate_salary(self):
        return self._salary + self._overtime_pay

    def inst_meth(self):
        base = super().inst_meth()
        return base + f" Overtime: {self._overtime_pay} "

    @classmethod
    def class_meth(cls):
        return f"{cls.role} - builds products"

obj= Employee("lokeswari","250000")
print(obj.inst_meth())

# 5. Vehicle Rental System
class Vehicle:
    agency = "Rent-A-Vehicle"

    def __init__(self, name, rental_rate):
        print("from __init__")
        self.name = name
        self.rental_rate = rental_rate
        self._available = True
        self.__internal_id = "V100"

    def calculate_rental(self, days):
        raise NotImplementedError("Implement in subclass")

    def inst_meth(self):
        return (f"Vehicle: {self.name}\n"
                f"Rate: {self.rental_rate}\n"
                f"class var: {Vehicle.agency}\n"
                f"protected var: {self._available}\n"
                f"private var: {self.__internal_id}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "Vehicle protected method"

    def __private_inst_meth(self):
        return "Vehicle private method"


class Car(Vehicle):
    vehicle_type = "Car"

    def __init__(self, name, rental_rate, insurance_cost=50.0):
        print("from __init__")
        super().__init__(name, rental_rate)
        self._insurance_cost = insurance_cost
        self.__car_code = "C100"

    def calculate_rental(self, days):
        return days * self.rental_rate + self._insurance_cost

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"insurance_cost: {self._insurance_cost}\n"

    @classmethod
    def class_meth(cls):
        return f"{cls.vehicle_type} for family"


class Bike(Vehicle):
    vehicle_type = "Bike"

    def __init__(self, name, rental_rate):
        print("from __init__")
        super().__init__(name, rental_rate)
        self._helmet_included = True
        self.__bike_code = "B100"

    def calculate_rental(self, days):
        return days * self.rental_rate

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"helmet_included: {self._helmet_included}\n"

    @classmethod
    def class_meth(cls):
        return f"{cls.vehicle_type} for solo riders"
    
obj= Vehicle("Honda","3000")
print(obj.inst_meth())

# 6. Hotel Reservation System
class Room:
    hotel_chain = "Grand Hotels"

    def __init__(self, room_type, price):
        print("from __init__")
        self.room_type = room_type
        self._price = price  # protected price
        self.__room_id = "R100"

    def display_info(self):
        return f"{self.room_type} priced at {self._price}"

    def inst_meth(self):
        return (f"Room: {self.room_type}\n"
                f"display: {self.display_info()}\n"
                f"class var: {Room.hotel_chain}\n"
                f"protected var price: {self._price}\n"
                f"private var id: {self.__room_id}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "Room protected method"

    def __private_inst_meth(self):
        return "Room private method"


class Customer:
    platform = "HotelBooking"

    def __init__(self, name):
        print("from __init__")
        self.name = name
        self._reservations = []
        self.__customer_id = "C100"

    def inst_meth(self):
        return (f"Customer: {self.name}\n"
                f"reservations: {[r.room_type for r in self._reservations]}\n"
                f"protected var: {self._reservations}\n"
                f"private id: {self.__customer_id}\n")

    def _prot_inst_meth(self):
        return "Customer protected method"

    def __private_inst_meth(self):
        return "Customer private method"


class Reservation:
    system = "Reservation System"

    def __init__(self, room: Room, customer: Customer, nights: int):
        print("from __init__")
        self.room = room
        self.customer = customer
        self.nights = nights
        self._confirmed = False
        self.__reservation_code = "RES100"

    def calculate_total(self):
        # room._price is protected; using it here is allowed
        return self.room._price * self.nights

    def confirm(self):
        self._confirmed = True
        self.customer._reservations.append(self.room)
        return f"Reservation confirmed: {self.__reservation_code}"

    def inst_meth(self):
        return (f"Reservation for {self.customer.name} - {self.room.room_type}\n"
                f"nights: {self.nights}\n"
                f"total: {self.calculate_total()}\n"
                f"protected confirmed: {self._confirmed}\n"
                f"private code: {self.__reservation_code}\n")

obj= Room("3-share","7500")
print(obj.inst_meth())

# 7. Student Management System
class Student:
    institution = "ABC Institute"

    def __init__(self, name, age, grades=None):
        print("from __init__")
        self.name = name
        self.age = age
        self._grades = grades or []
        self.__student_id = "S100"

    def display_info(self):
        return f"{self.name}, Age: {self.age}, Grades: {self._grades}"

    def inst_meth(self):
        return (f"Student: {self.display_info()}\n"
                f"class var: {Student.institution}\n"
                f"protected grades: {self._grades}\n"
                f"private id: {self.__student_id}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "Student protected method"

    def __private_inst_meth(self):
        return "Student private method"


class GraduateStudent(Student):
    program = "Masters"

    def __init__(self, name, age, grades=None, research_topic="N/A"):
        print("from __init__")
        super().__init__(name, age, grades)
        self._research_topic = research_topic
        self.__advisor = "Dr. X"

    def display_info(self):
        base = super().display_info()
        return f"{base}, Research: {self._research_topic}"

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"research_topic: {self._research_topic}\n"

    @classmethod
    def class_meth(cls):
        return f"{cls.program} program"

obj= Student("Lokeswari","21","A")
print(obj.inst_meth())


# 8. Inventory Management System
class ItemBase:
    warehouse = "Central Warehouse"

    def __init__(self, name, category, price, quantity):
        print("from __init__")
        self.name = name
        self.category = category
        self._price = price         # protected
        self.__quantity = quantity  # private

    def update_quantity(self, delta):
        if isinstance(delta, int):
            self.__quantity += delta
            return self.__quantity
        return "Invalid quantity update"

    def display_info(self):
        return f"{self.name} ({self.category}) - Price: {self._price}, Qty: {self.__quantity}"

    def inst_meth(self):
        return (f"{self.display_info()}\n"
                f"class var: {ItemBase.warehouse}\n"
                f"protected price: {self._price}\n"
                f"private qty: {self.__quantity}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "ItemBase protected method"

    def __private_inst_meth(self):
        return "ItemBase private method"


class Electronics(ItemBase):
    def __init__(self, name, price, quantity, warranty_period):
        print("from __init__")
        super().__init__(name, "Electronics", price, quantity)
        self._warranty_period = warranty_period
        self.__serial = "ELEC100"

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"warranty: {self._warranty_period}\n"


class Furniture(ItemBase):
    def __init__(self, name, price, quantity, material, dimensions):
        print("from __init__")
        super().__init__(name, "Furniture", price, quantity)
        self._material = material
        self.__dimensions = dimensions

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"material: {self._material}, dimensions: {self.__dimensions}\n"

obj= ItemBase("Apple","Fruits","100","5")
print(obj.inst_meth())


# 9. Social Media Platform
class Post:
    platform = "SocialNet"

    def __init__(self, author, content):
        print("from __init__")
        self.author = author
        self.content = content
        self._likes = 10000
        self.__post_id = "P100"

    def inst_meth(self):
        return (f"Post by {self.author}: {self.content}\n"
                f"likes: {self._likes}\n"
                f"private id: {self.__post_id}\n")


class UserBase:
    network = "Social Network"

    def __init__(self, username, email):
        print("from __init__")
        self.username = username
        self.email = email
        self._posts = []
        self.__user_id = "U100"

    def post(self, content):
        p = Post(self.username, content)
        self._posts.append(p)
        return f"{self.username} posted: {content}"

    def comment(self, content):
        return f"{self.username} commented: {content}"

    def inst_meth(self):
        return (f"User: {self.username} Email: {self.email}\n"
                f"posts_count: {len(self._posts)}\n"
                f"protected posts: {[p.content for p in self._posts]}\n"
                f"private id: {self.__user_id}\n")

    def _prot_inst_meth(self):
        return "UserBase protected method"

    def __private_inst_meth(self):
        return "UserBase private method"


class Admin(UserBase):
    privilege = "All"

    def __init__(self, username, email):
        print("from __init__")
        super().__init__(username, email)
        self._admin_level = 10
        self.__super_user = True

    def delete_post(self, post: Post):
        # allow deleting any post if present in any user's list is out of scope; simulate deletion
        # We'll simply return a message (in a fuller system you'd remove from a persistent store)
        return f"Admin {self.username} deleted post id {getattr(post, '_Post__post_id', 'unknown')}"

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"admin_level: {self._admin_level}\n"

obj= Post("Hema","Technology")
print(obj.inst_meth())

# 10. Game Development (RPG Game)
class Character:
    world = "Fantasy Land"

    def __init__(self, name, health, attack_power):
        print("from __init__")
        self.name = name
        self.health = health
        self._attack_power = attack_power
        self.__id = "CH100"

    def attack_enemy(self, enemy):
        if not isinstance(enemy, Character):
            return "Can only attack Character"
        damage = self._attack_power
        enemy._take_damage(damage)
        return f"{self.name} attacked {enemy.name} for {damage} damage"

    def _take_damage(self, amount):
        self.health -= amount
        return self.health

    def inst_meth(self):
        return (f"Character: {self.name}\n"
                f"Health: {self.health}\n"
                f"attack_power: {self._attack_power}\n"
                f"class var: {Character.world}\n"
                f"private id: {self.__id}\n"
                f"protected meth: {self._prot_inst_meth()}\n"
                f"private meth: {self.__private_inst_meth()}\n")

    def _prot_inst_meth(self):
        return "Character protected method"

    def __private_inst_meth(self):
        return "Character private method"


class Warrior(Character):
    def __init__(self, name, health, attack_power, armor=5):
        print("from __init__")
        super().__init__(name, health, attack_power)
        self._armor = armor
        self.__weapon = "Sword"

    def attack_enemy(self, enemy):
        # sword attack might deal extra damage
        damage = self._attack_power + 2
        enemy._take_damage(damage)
        return f"{self.name} slashes {enemy.name} for {damage} damage"

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"armor: {self._armor}\n"


class Mage(Character):
    def __init__(self, name, health, attack_power, mana=100):
        print("from __init__")
        super().__init__(name, health, attack_power)
        self._mana = mana
        self.__spell = "Fireball"

    def attack_enemy(self, enemy):
        # spell uses mana and deals variable damage
        if self._mana >= 10:
            damage = self._attack_power + 5
            self._mana -= 10
            enemy._take_damage(damage)
            return f"{self.name} casts {self.__spell} on {enemy.name} for {damage} damage"
        return "Not enough mana"

    def inst_meth(self):
        base = super().inst_meth()
        return base + f"mana: {self._mana}\n"
    
obj= Character("lisa","very good","unbeatable")
print(obj.inst_meth())
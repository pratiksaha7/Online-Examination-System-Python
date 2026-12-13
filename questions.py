questions = [

{
    "question": """What will be the output?

class Animal:
    def speak(self):
        print("Animal")

obj = Animal()
obj.speak()
""",
    "options": ["Error", "Animal", "speak", "None"],
    "answer": 1
},

{
    "question": """Which OOP concept allows a class to acquire properties of another class?""",
    "options": ["Encapsulation", "Inheritance", "Abstraction", "Polymorphism"],
    "answer": 1
},

{
    "question": """What will be the output?

class Test:
    pass

obj = Test()

print(type(obj))
""",
    "options": ["Test", "<class '__main__.Test'>", "object", "Error"],
    "answer": 1
},

{
    "question": """Which method is automatically called when an object is created?""",
    "options": ["__main__", "__start__", "__init__", "__call__"],
    "answer": 2
},

{
    "question": """What does 'self' represent inside a class?""",
    "options": [
        "Current object",
        "Parent object",
        "Class itself",
        "Global object"
    ],
    "answer": 0
},

{
    "question": """What will be the output?

class Demo:
    def __init__(self):
        print("Constructor")

obj = Demo()
""",
    "options": ["Nothing", "Constructor", "Demo", "Error"],
    "answer": 1
},

{
    "question": """Which OOP feature hides implementation details?""",
    "options": ["Inheritance", "Abstraction", "Object", "Constructor"],
    "answer": 1
},

{
    "question": """Which OOP feature bundles variables and methods together?""",
    "options": ["Inheritance", "Abstraction", "Encapsulation", "Polymorphism"],
    "answer": 2
},

{
    "question": """What is the correct keyword to create a class?""",
    "options": ["define", "struct", "class", "object"],
    "answer": 2
},

{
    "question": """What will be the output?

class Parent:
    def show(self):
        print("Parent")

class Child(Parent):
    pass

obj = Child()
obj.show()
""",
    "options": ["Parent", "Child", "Error", "Nothing"],
    "answer": 0
},

{
    "question": """Which function checks object type?""",
    "options": ["instance()", "typeof()", "isinstance()", "checktype()"],
    "answer": 2
},

{
    "question": """What will be the output?

class A:
    pass

class B(A):
    pass

print(issubclass(B, A))
""",
    "options": ["False", "0", "True", "Error"],
    "answer": 2
},

{
    "question": """Method overriding is related to:""",
    "options": [
        "Inheritance",
        "Abstraction",
        "Object Creation",
        "Constructor"
    ],
    "answer": 0
},

{
    "question": """What is polymorphism?""",
    "options": [
        "One interface many forms",
        "Multiple variables",
        "Multiple classes",
        "Multiple objects"
    ],
    "answer": 0
},

{
    "question": """Which keyword accesses parent class methods?""",
    "options": ["base", "super", "parent", "this"],
    "answer": 1
},

{
    "question": """What will be the output?

class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

obj = B()
obj.show()
""",
    "options": ["A", "B", "AB", "Error"],
    "answer": 1
},

{
    "question": """A class variable is shared by:""",
    "options": [
        "One object",
        "All objects",
        "Parent class only",
        "Constructor only"
    ],
    "answer": 1
},

{
    "question": """What is multiple inheritance?""",
    "options": [
        "One child many parents",
        "One parent many children",
        "Many objects",
        "Many constructors"
    ],
    "answer": 0
},

{
    "question": """Which module supports Abstract Classes in Python?""",
    "options": ["math", "abc", "os", "sys"],
    "answer": 1
},

{
    "question": """What decorator creates an abstract method?""",
    "options": [
        "@staticmethod",
        "@classmethod",
        "@abstractmethod",
        "@property"
    ],
    "answer": 2
},

{
    "question": """What will be the output?

class Student:

    school = "ABC"

s1 = Student()
s2 = Student()

print(s1.school == s2.school)
""",
    "options": ["True", "False", "None", "Error"],
    "answer": 0
},

{
    "question": """Which decorator creates a class method?""",
    "options": [
        "@classmethod",
        "@staticmethod",
        "@property",
        "@abstractmethod"
    ],
    "answer": 0
},

{
    "question": """Which decorator creates a static method?""",
    "options": [
        "@staticmethod",
        "@classmethod",
        "@property",
        "@classmethods"
    ],
    "answer": 0
},

{
    "question": """What is an instance variable?""",
    "options": [
        "Shared by all objects",
        "Belongs to a particular object",
        "Belongs to class",
        "Belongs to parent class"
    ],
    "answer": 1
},

{
    "question": """What will be the output?

class Test:
    count = 0

    def __init__(self):
        Test.count += 1

a = Test()
b = Test()

print(Test.count)
""",
    "options": ["0", "1", "2", "Error"],
    "answer": 2
}

]
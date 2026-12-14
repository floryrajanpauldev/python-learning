import pytest 

#validate integers
def test_equal_or_not_equal():
    assert 3 == 3  #pass
    assert 2 != 3  #pass
   # assert 5 == 2 fail

# validate instances
def test_is_instance():
    assert isinstance(3, int)  #pass
    assert isinstance("hello", str)  #pass
    assert not isinstance('10', int)  #pass
   # assert isinstance(3.5, int) fail
    assert isinstance(3.5, float)  #pass

# validate boolean
def test_boolean():
    assert True  #pass
    assert not False  #pass
   # assert False fail
    assert ('hello' == 'world') is False  #pass

# validate type
def test_type():
    assert type(3) == int  #pass
    assert type("hello") == str  #pass
    assert type(3.5) == float  #pass
   # assert type(True) == int fail  

#validate greater than or less than
def test_greater_than_or_less_than():
    assert 5 > 3  #pass
    assert 2 < 4  #pass
   # assert 3 > 5 fail
    assert 10 >= 10  #pass
    assert 7 <= 8  #pass
   # assert 9 <= 7 fail

#validate list
def test_list():
    my_list = [1, 2, 3, 4, 5]
    assert len(my_list) == 5  #pass
    assert my_list[0] == 1  #pass
    assert my_list[-1] == 5  #pass
   # assert my_list[2] == 4 fail
    assert 3 in my_list  #pass
    assert 6 not in my_list  #pass
    any_list =[False, False]
    assert not any(any_list)  #pass


class Student:
    def __init__(self, first_name:str, last_name:str, major:str, year:int):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.year = year

@pytest.fixture
def default_student():
    return Student("John", "Doe", "Computer Science", 3)

def test_student_attributes(default_student):
    assert default_student.first_name == "John"  #pass
    assert default_student.last_name == "Doe"  #pass
    assert default_student.major == "Computer Science"  #pass
    assert default_student.year == 3  #pass
   # assert default_student.year == 2 fail


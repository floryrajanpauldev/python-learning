"""
String formatting   
"""

first_name = "John"
print(first_name)

#concat
print("Hi" + first_name)

#f string
print(f"f string: Hi {first_name}")

#format
sentence = "Format: Hi {} "
print(sentence.format(first_name))

last_name = "Smith"
sentence = "Format: Hi {} {}"
print(sentence.format(first_name, last_name))
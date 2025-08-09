import re
from collections import Counter

# Exercise level 1

# Number 1
paragraph = """I love teaching. If you do not love teaching
what else can you love. I love Python if you do not love
something which can give you all the capabilities to develop
an application what else can you love."""
regex_pattern = r"\w+"
matches = re.findall(regex_pattern, paragraph, re.I)
# count word frequencies
counter = Counter(matches)
# word and frequencies sorted in array in tuple forme
word_and_frequency_list = counter.most_common()
# print(word_and_frequency_list)
# Display the most frequency word
# print(counter.most_common(1))
word, frequency = counter.most_common(1)[0]
print(f"The most common word is : {word}")

# Number 2
points = ["-12", "-4", "-3", "-1", "0", "4", "8"]
sorted_points = sorted(map(int, points))
print(sorted_points)

# Extract the two further particles
first_further_particle, *other_points, second_further_particle = sorted_points
# Calulate the distance
distance = second_further_particle - (first_further_particle)
print(distance)

# Exercise level 2


def is_valid_variable(var):
    regex_pattern = r"^[A-Za-z_]\w*$"
    if re.match(regex_pattern, var) is not None:
        print("True")
    else:
        print("False")


is_valid_variable("first_name")  # True
is_valid_variable("first-name")  # False
is_valid_variable("1first_name")  # False
is_valid_variable("firstname")  # True

# Exercise level 3
sentence = """%I $am@% a %tea@cher%, &and& I lo%#ve
%tea@ching%;. There $is nothing; &as& mo@re rewarding as
educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching
m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s
mo@tivate yo@u to be a tea@cher!?"""


def clean_text(txt):
    regex_pattern = r"[%$@&#;!?]"
    return re.sub(regex_pattern, "", txt)


print(clean_text(sentence))


def most_frequent_words(func):
    pass

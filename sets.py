empty_set = set();

#set with values - both ways work

numbers = {1, 2, 3, 4, 5};
print(numbers);

fruits = set(["apple", "banana", "cherry", "apple"]);
print(fruits);

# from a list remove duplicates by converting to a set.

scores = [85, 90, 75, 85, 90];
unique_scores = set(scores);
print(unique_scores);
length = len(unique_scores);
print(length);
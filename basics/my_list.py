
age = 25;
has_license = False;

my_list = ["Alice",12,age,True,has_license];
print(my_list[4]);
has_license = my_list[-1];

my_list[0] = "Bob";
print(my_list[0]);

my_list.insert(2,"Charlie");
print(my_list);
my_list.append("David");
print(my_list);
my_list.remove(12);
print(my_list); 
my_list.pop(3);
print(my_list);

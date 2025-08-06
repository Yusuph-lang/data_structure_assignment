# 1. Accept user input to create a list of integers and compute the sum
int_list = []
n = int(input("How many integers do you want to enter? "))
for _ in range(n):
    num = int(input("Enter an integer: "))
    int_list.append(num)
print("Sum of all integers:", sum(int_list))

# 2. Tuple of favorite books and print each on a separate line
favorite_books = ("1984", "To Kill a Mockingbird", "The Hobbit", "Pride and Prejudice", "The Great Gatsby")
print("\nMy favorite books:")
for book in favorite_books:
    print(book)

# 3. Dictionary to store person info from user input
person = {}
person['name'] = input("\nEnter your name: ")
person['age'] = input("Enter your age: ")
person['favorite_color'] = input("Enter your favorite color: ")
print("Person info:", person)

# 4. Accept user input to create two sets and find their intersection
set1 = set(map(int, input("\nEnter integers for the first set (space-separated): ").split()))
set2 = set(map(int, input("Enter integers for the second set (space-separated): ").split()))
common_elements = set1 & set2
print("Common elements:", common_elements)

# 5. List comprehension for words with odd number of characters
words = ["apple", "banana", "kiwi", "grape", "orange", "fig"]
odd_length_words = [word for word in words if len(word) % 2 == 1]
print("\nWords with odd number of characters:", odd_length_words)
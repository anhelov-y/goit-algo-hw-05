class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash(key)
        bucket = self.table[index]

        for item in bucket:
            if item[0] == key:
                item[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        index = self.hash(key)
        bucket = self.table[index]

        for item in bucket:
            if item[0] == key:
                return item[1]
        return None

    def delete(self, key):
        index = self.hash(key)
        bucket = self.table[index]

        for i, item in enumerate(bucket):
            if item[0] == key:
                bucket.pop(i)
                return True
        return False


# приклад використання
ht = HashTable()
ht.insert("name", "Alex")
ht.insert("age", 21)

print("Before delete:", ht.table)
print("Delete age:", ht.delete("age"))
print("After delete:", ht.table)
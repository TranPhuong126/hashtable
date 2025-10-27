from chaining_hash_table import HashTableChaining
from open_addressing_hash_table import HashTableOpenAddressing

print("===== Chaining =====")
ht1 = HashTableChaining(10)
ht1.insert("apple", "fruit")
ht1.insert("car", "vehicle")
print(ht1.get("apple"))
print(ht1.get("car"))

print("===== Open Addressing =====")
ht2 = HashTableOpenAddressing(10)
ht2.insert("apple", "fruit")
ht2.insert("car", "vehicle")
print(ht2.get("apple"))
print(ht2.get("car"))


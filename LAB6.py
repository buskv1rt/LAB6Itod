A = (0, 1, 2, 3)
print(A[:2])

genres_tuple = ("pop", "rock", "soul", "hard rock", "soft rock", "R&B", "progressive rock", "disco")
print(len(genres_tuple))
print(genres_tuple[3])
print(genres_tuple[3:6])
print(genres_tuple[:2])
print(genres_tuple.index("disco"))

C_tuple = (-5, 1, -3)
print(sorted(C_tuple))

a_list = [1, "hello", [1, 2, 3], True]
print(a_list[1])
print(a_list[1:4])

A = [1, "a"]
B = [2, 1, "d"]
print(A + B)

B = ["a", "b", "c"]
print(B[:2])
B[0] = "A"
print(B)

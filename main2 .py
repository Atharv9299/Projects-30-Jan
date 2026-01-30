set1 = set(map(int, input("Enter elements of first set: ").split()))
set2 = set(map(int, input("Enter elements of second set: ").split()))

sym_diff = set1.symmetric_difference(set2)
                                    
print("Symmetric Difference:", sym_diff)

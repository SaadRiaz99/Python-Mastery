original = [[1, 2], [3, 4]]
alias = original            # Same list
shallow = original.copy()   # Outer list new, inner lists still shared!

shallow.append(99)
shallow.insert(2, 19)
print(original)   # [[1, 2], [3, 4]]  <- Not a trap!
print(shallow)    # [[1, 2], [3, 4], 99]  <- Not a trap!
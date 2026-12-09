# Stacks follow the LIFO order (Last in First Out)

# methods stack has (push , pop , peek) all for the top entry only

# All the above mentioned operations are done in O(1) time complexity

# Classic problem (valid paranteheses)

# example ([{}])

def is_balanced(text):
    stack = []

    pairs = {")":"(" , "}":"{" , "]":"["}

    for ch in text:
        if ch in "({[":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0


a = is_balanced("[{(}}]")
print(a)
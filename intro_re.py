import re

#pattern = "was"
pattern = r"[A-Z]+was"


text = "lorem100 ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt Awas ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum Swas ."

match = re.search(pattern, text)
#print(match)

matches = re.finditer(pattern, text)
for match in matches:
    print(match)

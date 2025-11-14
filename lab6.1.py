author_dict = {}
while True:
    line = input("Введите автора и название произведения:").strip()
    if line == "":
        break
    author, title = line.split(":")
    if author not in author_dict:
        author_dict[author] = title
for author, title in author_dict.items():
    print(f"{author}: {title}")

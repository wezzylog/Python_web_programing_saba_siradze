

# ინგლისური ასოები კლავიატურის სამი რიგის მიხედვით
rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]

# ორი ლექსიკონი: ერთი დასაშიფრად, მეორე გასაშიფრად
encrypt_map = {}
decrypt_map = {}

for row in rows:
    for i in range(len(row)):
        # მარჯვენა მეზობელი; % გვეხმარება, რომ რიგის ბოლოს პირველზე გადავიდეს
        # (მაგ. p -> q, l -> a, m -> z)
        right = row[(i + 1) % len(row)]
        encrypt_map[row[i]] = right
        # განშიფვრა საპირისპირო მიმართულებაა
        decrypt_map[right] = row[i]


def convert(text, mapping):
    result = ""
    for ch in text:
        # თუ სიმბოლო a-z-ია, ვცვლით; სხვა ყველაფერს (დიდი ასოები, ციფრები, ჰარი...) ვტოვებთ
        result += mapping.get(ch, ch)
    return result


# ვთხოვთ მომხმარებელს e ან d-ს, სანამ სწორს არ შეიყვანს
action = input("Enter action (e/d): ")
while action != "e" and action != "d":
    action = input("Enter action (e/d): ")

text = input("Enter text: ")

if action == "e":
    print(convert(text, encrypt_map))
else:
    print(convert(text, decrypt_map))
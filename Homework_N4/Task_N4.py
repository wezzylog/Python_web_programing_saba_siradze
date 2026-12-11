
def merge_sorted(list1, list2, reverse=False):
    result = []

    # ორი "თითი": i პირველ სიაზე დგას, j მეორეზე
    i = 0
    j = 0

    # სანამ ორივე სიაში კიდევ დარჩენილია ელემენტები,
    # ვადარებთ მიმდინარე წევრებს და პატარას ვაგდებთ შედეგში
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1

    # ერთ-ერთი სია გათავდა, მეორის ნაშთი უკვე დალაგებულია,
    # ამიტომ პირდაპირ ბოლოში ვამატებთ
    while i < len(list1):
        result.append(list1[i])
        i += 1
    while j < len(list2):
        result.append(list2[j])
        j += 1

    # თუ კლებადობით გვინდა, უბრალოდ ვატრიალებთ მიღებულ სიას
    if reverse:
        result = result[::-1]

    return result


# მაგალითები პირობიდან
print(merge_sorted([1, 3, 10], [0, 4, 7, 9]))          # [0, 1, 3, 4, 7, 9, 10]
print(merge_sorted([1, 3, 10], [0, 4, 7, 9], True))    # [10, 9, 7, 4, 3, 1, 0]

# დებაგინგი (ცარიელი სია, განმეორებადი რიცხვები)
print(merge_sorted([], [2, 5]))                        # [2, 5]
print(merge_sorted([1, 2, 2], [2, 3], reverse=True))   # [3, 2, 2, 2, 1]
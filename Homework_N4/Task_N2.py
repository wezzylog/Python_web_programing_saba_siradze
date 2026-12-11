# gcd - უდიდესი საერთო გამყოფი

def gcd(a, b):
    # ევკლიდეს ალგორითმი: სანამ b არ გახდება 0,
    # a-ს ვანაცვლებთ b-თი, b-ს კი a % b-თი
    while b != 0:
        a, b = b, a % b
    return a


def print_gcd(a, b):
    # ეს ფუნქცია მხოლოდ ბეჭდავს შედეგს, დათვლას gcd აკეთებს.
    # ცალ-ცალკე იმიტომ გავწერე, რომ მე-3 ამოცანაში gcd-ს იმპორტი მარტივად გაკეთდეს
    print(f"GCD of {a} and {b} is {gcd(a, b)}.")


if __name__ == "__main__":
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print_gcd(a, b)

    # დებაგინგისთვის მონაცემების ამობეჭვდა
    print_gcd(1000, 400)
    print_gcd(10000, 17)
    print_gcd(48, 18)
    print_gcd(7, 7)
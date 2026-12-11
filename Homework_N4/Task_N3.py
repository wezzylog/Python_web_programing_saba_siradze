# უმცირესი საერთო ჯერადი - LCM

# წინა ამოცანის ფაილიდან ვიღებთ უკვე დაწერილ gcd ფუნქციას
from Homework_N4/Task_N2 import gcd


def print_lcm(a, b):
    # ფორმულა: lcm(a, b) = a * b / gcd(a, b)
    # გაყოფისას // ვიყენებ, რომ შედეგი მთელი რიცხვი დარჩეს და არა 2000.0
    lcm = a * b // gcd(a, b)
    print(f"LCM of {a} and {b} is {lcm}.")


if __name__ == "__main__":
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print_lcm(a, b)

    # შემოწმება რამდენიმე მაგალითზე
    print_lcm(1000, 400)   # უნდა იყოს 2000
    print_lcm(500, 50)     # უნდა იყოს 500
    print_lcm(4, 6)        # უნდა იყოს 12
    print_lcm(7, 13)       # უნდა იყოს 91

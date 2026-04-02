print("- Program FizzBuzz 1-100 -\n")

for angka in range(1, 101):
    if angka % 3 == 0 and angka % 5 == 0:
        print("FizzBuzz")
    elif angka % 3 == 0:
        print("Mendesis")
    elif angka % 5 == 0:
        print("Berdengung")
    else:
        print(angka)
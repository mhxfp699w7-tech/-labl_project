
# lab_variables_operators.py
# Зертханалық жұмыс 2: Айнымалылар мен операторлар

# 1) Екі санның қосындысы
a = float(input("a енгізіңіз: "))
b = float(input("b енгізіңіз: "))
print("Қосындысы:", a + b)

# 2) Айырмасы және көбейтіндісі
a = float(input("a енгізіңіз: "))
b = float(input("b енгізіңіз: "))
print("Айырмасы:", a - b)
print("Көбейтіндісі:", a * b)

# 3) Нақты бөлу
a = float(input("a енгізіңіз: "))
b = float(input("b енгізіңіз: "))
if b == 0:
    print("0-ге бөлуге болмайды")
else:
    print("Бөлінді:", a / b)

# 4) Бүтін бөлу және қалдық
a = int(input("a енгізіңіз: "))
b = int(input("b енгізіңіз: "))
if b == 0:
    print("0-ге бөлуге болмайды")
else:
    print("Бүтін бөлу:", a // b)
    print("Қалдық:", a % b)

# 5) Дәрежелеу
n = int(input("n енгізіңіз: "))
print("n^2 =", n**2)
print("n^3 =", n**3)

# 6) Айнымалы типтері
x = 10
y = 3.14
z = "AI"
print(type(x), type(y), type(z))

# 7) Мәтіндерді біріктіру
first_name = input("Атыңыз: ")
last_name = input("Тегіңіз: ")
print(f"Сәлем, {first_name} {last_name}!")

# 8) Жасқа байланысты есептеу
age = int(input("Жасыңызды енгізіңіз: "))
print("10 жылдан кейін:", age + 10)

# 9) Минутты секундқа айналдыру
m = int(input("Минут енгізіңіз: "))
print("Секунд:", m * 60)

# 10) Жалпы секунд
h = int(input("Сағат: "))
m = int(input("Минут: "))
s = int(input("Секунд: "))
print("Жалпы секунд:", h*3600 + m*60 + s)

# 11) Орташа мән
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
print("Орташа мән:", (a + b + c) / 3)

# 12) Бағаны пайызбен өсіру
price = float(input("Баға: "))
percent = float(input("Пайыз: "))
print("Жаңа баға:", price + price * percent / 100)

# 13) Температура түрлендіру
c = float(input("Цельсий: "))
f = c * 9 / 5 + 32
print("Фаренгейт:", f)

# 14) Шеңбер ұзындығы
r = float(input("Радиус: "))
pi = 3.14159
print("Шеңбер ұзындығы:", 2 * pi * r)

# 15) Тік төртбұрыш
a = float(input("a: "))
b = float(input("b: "))
print("Ауданы:", a * b)
print("Периметрі:", 2 * (a + b))

# 16) Салыстыру
a = float(input("a: "))
b = float(input("b: "))
print(a > b, a < b, a == b)

# 17) Жұп/тақ
n = int(input("n енгізіңіз: "))
if n % 2 == 0:
    print("Жұп")
else:
    print("Тақ")

# 18) Диапазон тексеру
x = float(input("x енгізіңіз: "))
if 0 <= x <= 100:
    print("Дұрыс диапазон")
else:
    print("Диапазоннан тыс")

# 19) Жұмыс жасы
age = int(input("Жас: "))
if age >= 18 and age <= 60:
    print("Жұмыс жасында")
else:
    print("Жұмыс жасында емес")

# 20) Меншіктеу операторлары
a = int(input("a бастапқы мәні: "))
a += 5
print(a)
a -= 2
print(a)
a *= 3
print(a)
a //= 2
print(a)

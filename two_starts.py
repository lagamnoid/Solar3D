from vpython import *

#  Заметки: текстура неба - натянуть на большую сферу

# Stars = sphere(pos=vector(0, 0, 0), radius=500, texture="Textures\Galaxy.jpg")
# Stars.opacity = 1

# РАБОТАЕТ!!!!
# Stars = sphere(pos=vector(0, 0, 0), radius=100, texture={"file": "Textures\Galaxy.jpg"})
# scene.lights = []
# lamp1 = distant_light(pos=vector(0, 0, 0), direction=vector(0, 1, 2))
# Sun.emissive = False



# Создаем класс Planet на основе класса sphere
class Planet(sphere):
    def __init__(self, pos, radius, mass, impulse, texture, name, rotation_speed):  # Атрибуты класса, которые указываются при создании планеты
        super().__init__(pos=pos, radius=radius, make_trail=False, texture=texture, shininess=0)  # Унаследованные атрибуты
        self.mass = mass  # Новый атрибут: масса (для рассчета силы притяжения)
        self.impulse = impulse  # Новый атрибут: импульс (для запуска системы в движение и для корректировки этого движения)
        self.force = vector(0, 0, 0)  # Новый атрибут: сила притяжения (действующая на объект)
        self.name = name  # Новый атрибут: название
        self.startmass = mass  # Новый атрибут: стартовая масса
        self.rotation_speed = rotation_speed  # Новый атрибут: скорость вращения вокруг своей оси


# Функция для расчета силы притяжения между двумя телами (по Закону всемирного тяготения Ньютона)
def GForce(b1, b2):
    f_vector = b1.pos - b2.pos   # Определяем вектор, в котором действует гравитация от тела 2 на тело 1
    f_magnitude = mag(f_vector)  # Определяем магнитуду вектора гравитации(расстояние между телами)
    g = 1                        # Реальное значение G = 6.67e-11, а здесь мы используем 1 для упрощения модели
    f = (g*b1.mass*b2.mass) / f_magnitude**2  # Определяем силу притяжения по Ньютону: произведение масс делим на квадрат расстояния
    f_v = -f*f_vector/f_magnitude  # Определяем силу притяжения для тела 1 с учетом ее направления (минус означает притяжение к телу 2)
    return f_v  # Возвращаем силу притяжения, котроя действует от тела 2 на тело 1


#  Функция для коррекции положения тел
def correction(body):
    #  При создании анимации для более точного вычисления позиции тел используется т. н. "Метод Эйлера",
    #  такой способ можно найти в открытых источнииках (YouTube, Habr), но грубо работать будет и без него
    dx = 0.0001  # Шаг расчета для метода Эйлера
    # Корректируем импульс(исходя из силы притяжения) и координаты(исходя из импульса и массы)
    body.impulse = body.impulse + body.force * dx
    body.pos = body.pos + body.impulse / body.mass * dx


# Сумарная сила притяжения
def sumGForce(body):
    body.force = vector(0, 0, 0)
    for el in Solar:
        if body != el:  # Не считаем притяжение самого к себе
            body.force = body.force + GForce(body, el)  # Складываем силу притяжения всех тел


def change_rate():
    global a
    a = sl1.value


def change_rotate():
    global b
    b = sl3.value
    wtext2.text = str(b) + "%"


def button1_pressed():
    global bodytoremove1
    global bodytoremove2
    global pause
    global collision
    if not pause:
        pause = True
        button1.background = color.gray(0.5)
    else:
        pause = False
        button1.background = color.white
        if collision:  # Запуск после столкновения
            collision = False
            wtext1.text = " "
            if bodytoremove1 != Sun and bodytoremove1 != Sun2:

                Solar.remove(bodytoremove1)
                bodytoremove1.visible = False
                bodytoremove1.clear_trail()

            if bodytoremove2 != Sun and bodytoremove2 != Sun2:
                Solar.remove(bodytoremove2)
                bodytoremove2.visible = False
                bodytoremove2.clear_trail()

            names1 = []
            for el1 in Solar:  # Обновляем список названий планет для меню
                names1.append(el1.name)
            menu1.choices = names1
            scene.camera.follow(Sun)


def change_mass():
    global c
    c = sl2.value
    Solar[menu1.index].mass = c / 100 * Solar[menu1.index].startmass
    wtext3.text = (str(c) + "%")


def menu1ch():
    sl2.value = Solar[menu1.index].mass / Solar[menu1.index].startmass * 100
    wtext3.text = str(sl2.value) + "%"
    scene.camera.follow(Solar[menu1.index])


def trajectory():
    if ch1.checked:
        for el in Solar:
            if el != Sun and el != Sun2:
                el.make_trail = True
    else:
        for el in Solar:
            el.clear_trail()
            el.make_trail = False


def camerabut():
    scene.forward = vector(Solar[menu1.index].pos.x, Solar[menu1.index].pos.y, Solar[menu1.index].pos.z - 1)
    scene.up = vector(0, 0, 1)


def comet1():
    Comet1 = Planet(vector(10, 10, 50), 0.1, 0.0001, vector(-0.001, -0.001, -0.02), {"file": "Textures\comet.jpg"}, "Комета1", 0)
    if ch1.checked:
        Comet1.make_trail = True
    Solar.append(Comet1)
    names1 = []
    for el in Solar:
        names1.append(el.name)
    menu1.choices = names1


def comet2():
    Comet2 = Planet(vector(10, 20, 50), 0.1, 0.0001, vector(-0.001, -0.001, -0.012), {"file": "Textures\comet.jpg"}, "Комета2", 0)
    if ch1.checked:
        Comet2.make_trail = True
    Solar.append(Comet2)
    names1 = []
    for el in Solar:
        names1.append(el.name)
    menu1.choices = names1


def comet3():
    Comet3 = Planet(vector(10, 30, 50), 0.1, 0.0001, vector(-0.001, -0.001, -0.0073), {"file": "Textures\comet.jpg"}, "Комета3", 0)
    if ch1.checked:
        Comet3.make_trail = True
    Solar.append(Comet3)
    names1 = []
    for el in Solar:
        names1.append(el.name)
    menu1.choices = names1


def comet():
    Comet = Planet(vector(comet_x, comet_y, comet_z), 0.1, comet_m, vector(comet_impulse_x, comet_impulse_y, comet_impulse_z), {"file": "Textures\comet.jpg"}, "Комета", 0)
    if ch1.checked:
        Comet.make_trail = True
    Solar.append(Comet)
    names1 = []
    for el in Solar:
        names1.append(el.name)
    menu1.choices = names1


def winput1ch():
    global comet_x
    comet_x = winput1.number


def winput2ch():
    global comet_y
    comet_y = winput2.number


def winput3ch():
    global comet_z
    comet_z = winput3.number


def winput4ch():
    global comet_m
    comet_m = winput4.number


def winput5ch():
    global comet_impulse_x
    comet_impulse_x = winput5.number


def winput6ch():
    global comet_impulse_y
    comet_impulse_y = winput6.number


def winput7ch():
    global comet_impulse_z
    comet_impulse_z = winput7.number


# Создаем рабочую область для модели
scene.height = 600
scene.width = 1520
scene.title = "<b>Гравитационная модель Солнечной системы</b>"
scene.autoscale = False  # Отключение автомасштабирования сцены

#Current
# Юпитер вокруг центра масс
Sun = Planet(vector(0, 0, 0), 4, 332940, vector(0, -15000000, 0), {"file": "Textures\Sun.jpg"}, "Солнце1", 0.0118)
Sun2 = Planet(vector(-70, 0, 0), 4, 332940, vector(0, 15000000, 0), {"file": "Textures\Sun.jpg"}, "Солнце2", 0.0118)
Earth2 = Planet(vector(-87, 0, 0), 0.35, 0.8, vector(0, 140, 0), {"file": "Textures\Earth.jpg"}, "Земля2", 0.3)
Earth = Planet(vector(17, 0, 0), 0.35, 0.8, vector(0, -140, 0), {"file": "Textures\Earth.jpg"}, "Земля1", 0.3)
# Mars2 = Planet(vector(-70, -20, 0), 0.35, 1, vector(100, 0, 0), {"file": "Textures\Mars.jpg"}, "Марс2", 0.3)
Jopater = Planet(vector(-35, 100, 0), 1.5, 10, vector(0, 0, 885), {"file": "Textures\Jupiter.jpg"}, "Жупитер", 0.3)

#INteresting model

# Sun = Planet(vector(0, 0, 0), 4, 332940, vector(0, -15000000, 0), {"file": "Textures\Sun.jpg"}, "Солнце1", 0.0118)
# Sun2 = Planet(vector(-60, 0, 0), 4, 332940, vector(0, 15000000, 0), {"file": "Textures\Sun.jpg"}, "Солнце2", 0.0118)
# Earth2 = Planet(vector(-77, 0, 0), 0.35, 0.8, vector(0, 140, 0), {"file": "Textures\Earth.jpg"}, "Земля2", 0.3)
# Earth = Planet(vector(17, 0, 0), 0.35, 0.8, vector(0, -140, 0), {"file": "Textures\Earth.jpg"}, "Земля1", 0.3)
# # Mars2 = Planet(vector(-60, -20, 0), 0.35, 1, vector(100, 0, 0), {"file": "Textures\Mars.jpg"}, "Марс2", 0.3)

#Base Solar
# Mercury = Planet(vector(9.5, 0, 0), 0.15, 0.1, vector(0, 18.55, 0), {"file": "Textures\Mercury.jpg"}, "Меркурий", 0.0051)
# Venus = Planet(vector(13.5, 0, 0), 0.3, 0.8, vector(0, 125, 0), {"file": "Textures\Venus.jpg"}, "Венера", -0.0012)
# Earth = Planet(vector(17, 0, 0), 0.35, 1, vector(0, 140, 0), {"file": "Textures\Earth.jpg"}, "Земля", 0.3)
# Mars = Planet(vector(23, 0, 0), 0.2, 0.1, vector(0, 12.1, 0), {"file": "Textures\Mars.jpg"}, "Марс", 0.3)
# Jupiter = Planet(vector(40, 0, 0), 1.5, 318, vector(0, 29000, 0), {"file": "Textures\Jupiter.jpg"}, "Юпитер", 0.7254)
# Saturn = Planet(vector(50, 0, 0), 1.2, 95, vector(0, 7700, 0), {"file": "Textures\Saturn.jpg"}, "Сатурн", 0.6857)
# Uranus = Planet(vector(65, 0, 0), 0.8, 15, vector(0, 1080, 0), {"file": "Textures\The_Uranus.jpg"}, "Уран", -0.4176)
# Neptune = Planet(vector(80, 0, 0), 0.8, 17, vector(0, 1100, 0), {"file": "Textures\The_Neptune.jpg"}, "Нептун", 0.4509)


# Создаем Солнечную систему
Solar = [Sun, Sun2, Earth2, Earth, Jopater]
for element in Solar:
    element.rotate(angle=90/57.2958)  # Поворачиваем на 90 градусов, но угол задается в радианах


scene.lights[0].colors = color.gray(0.3)
scene.lights[1].colors = color.gray(0.3)
scene.range = 18  # Стартовый размер сцены
lamp = local_light(pos=vector(0, 0, 0), color=color.white)  # Создаем лампу внутри Солнца
Sun.emissive = True  # Солнце = источник света
scene.follow(Earth)


a = 30
b = 2
c = 100
comet_x = 44
comet_y = 10
comet_z = 10
comet_m = 0.0001
comet_impulse_x = -0.001
comet_impulse_y = -0.001
comet_impulse_z = -0.005


wtext1 = wtext(text="          ")
scene.append_to_caption("\n\n   ")
button1 = button(bind=button1_pressed, text=" Пауза ", background=color.white)

scene.append_to_caption("     Скорость анимации: ")
sl1 = slider(bind=change_rate, min=30, max=1000, value=a, length=730)
scene.append_to_caption("   Скорость вращения вокруг своей оси: ")
sl3 = slider(bind=change_rotate, min=0, max=100, value=b, step=1, length=220)
wtext2 = wtext(text=str(b) + "%")
scene.append_to_caption("\n\n")
scene.append_to_caption("   Выбрать объект: ")


pause = False
collision = False
names = []
for element in Solar:  # Создаем список названий планет для меню
    names.append(element.name)
menu1 = menu(bind=menu1ch, choices=names, index=3)  # Меню
scene.append_to_caption('       Изменить массу: ')
sl2 = slider(bind=change_mass, min=50, max=200, value=c, step=1, length=590)
wtext3 = wtext(text=str(c) + "%")
scene.append_to_caption("       Отображать траектории: ")
ch1 = checkbox(bind=trajectory, checked=False)
scene.append_to_caption("       ")
button2 = button(bind=camerabut, text="  Выровнять камеру  ")
scene.append_to_caption("\n\n   ")

button3 = button(bind=comet1, text=" Комета 1 ")
scene.append_to_caption("    ")
button4 = button(bind=comet2, text=" Комета 2 ")
scene.append_to_caption("    ")
button5 = button(bind=comet3, text=" Комета 3 ")
scene.append_to_caption("         ")
button6 = button(bind=comet, text=" Создать и запустить комету: ")
scene.append_to_caption("  X: ")
winput1 = winput(bind=winput1ch, type="numeric", text=comet_x, width=50)
scene.append_to_caption("  Y: ")
winput2 = winput(bind=winput2ch, type="numeric", text=comet_y, width=50)
scene.append_to_caption("  Z: ")
winput3 = winput(bind=winput3ch, type="numeric", text=comet_z, width=50)
scene.append_to_caption("  Масса: ")
winput4 = winput(bind=winput4ch, type="numeric", text=comet_m, width=70)
scene.append_to_caption("  Импульс X: ")
winput5 = winput(bind=winput5ch, type="numeric", text=comet_impulse_x, width=70)
scene.append_to_caption("  Импульс Y: ")
winput6 = winput(bind=winput6ch, type="numeric", text=comet_impulse_y, width=70)
scene.append_to_caption("  Импульс Z: ")
winput7 = winput(bind=winput7ch, type="numeric", text=comet_impulse_z, width=70)


# Основной цикл программы
while True:
    rate(a)  # Скорость анимации
    if not pause:
        # Сумарная сила притяжения для каждого тела
        for element in Solar:
            sumGForce(element)
        #  Анимация
        for element in Solar:
            correction(element)
            element.rotate(angle=element.rotation_speed*b/100, axis=vector(0, 0, 1))

        # Проверка на столкновение
        for element1 in Solar:
            for element2 in Solar:
                if element1 != element2:
                    if mag(element1.pos - element2.pos) < (element1.radius + element2.radius):  # Если расстояние между центрами меньше суммы радиусов
                        wtext1.text = ("<b>!!!Столкновение!!!</b>: %s и %s" % (element1.name, element2.name))
                        print("<b>!!!Столкновение!!!</b>: %s и %s" % (element1.name, element2.name))
                        bodytoremove1 = element1
                        bodytoremove2 = element2
                        if element1 != Sun:
                            element1.color = vector(3, 1, 1)
                        if element2 != Sun:
                            element2.color = vector(3, 1, 1)
                        scene.camera.follow(element1)
                        pause = True
                        button1.background = color.red
                        collision = True
                        break  # Выход из вложенного цикла при столкновении
            if collision:
                break  # Выход из внешнего цикла при столкновении

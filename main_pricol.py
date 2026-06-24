from vpython import *


# Создаем класс Planet на основе класса sphere
class Planet(sphere):
    def __init__(self, pos, radius, mass, impulse):  # Атрибуты класса, которые указываются при создании планеты
        super().__init__(pos=pos, radius=radius, make_trail=True)  # Унаследованные атрибуты
        self.mass = mass  # Новый атрибут: масса (для рассчета силы притяжения)
        self.impulse = impulse  # Новый атрибут: импульс (для запуска системы в движение и для корректировки этого движения)
        self.force = vector(0, 0, 0)  # Новый атрибут: сила притяжения (действующая на объект)

# Функция для расчета силы притяжения между двумя телами (по Закону всемирного тяготения Ньютона)
def GForce(b1, b2):
    f_vector = b1.pos - b2.pos   # Определяем вектор, в котором действует гравитация от тела 2 на тело 1
    f_magnitude = mag(f_vector)  # Определяем магнитуду вектора гравитации(расстояние между телами)
    g = 1                        # Реальное значение G = 6.67e-11, а здесь мы используем 1 для упрощения модели
    f = (g*b1.mass*b2.mass) / f_magnitude**2  # Определяем силу притяжения по Ньютону: произведение масс делим на квадрат расстояния
    f_v = -f*f_vector/f_magnitude  # Определяем силу притяжения для тела 1 с учетом ее направления (минус означает притяжение к телу 2)
    return f_v  # Возвращаем силу притяжения, котроя действует от тела 2 на тело 1

# def chmass():
#     if ch1.checked:
#         Mars.mass = -1
#     else:
#         Mars.mass = 0.2


# Создаем рабочую область для модели
scene.height = 600
scene.width = 1400
scene.title = "<b>Гравитационная модель Солнечной системы</b>"

# Sun = Planet(vector(0, 0, 0), 3, 1000, vector(0, 0, 0))
# Sun.trail_color = color.yellow
# Sun.color = color.yellow
# Earth = Planet(vector(10, 0, 0), 1, 1, vector(0, 10, 0))
# Earth.trail_color = color.blue
# Earth.color = color.cyan
# Mars = Planet(vector(11, 0, 0), 0.2, 0.5, vector(0, 3.5, 2))
# scene.follow(Mars)
# Mars = Planet(vector(20, 0, 0), 0.5, 0.5, vector(0, 3.5, 0))
# Mars.trail_color = color.red
# Mars.color = color.red
# Jupiter = Planet(vector(20, 0, 0), 3, 1000, vector(0, 11.5, 0))
# Jupiter = Planet(vector(30, 0, 0), 1.5, 2, vector(0, 11.5, 0))
# Jupiter.trail_color = color.orange
# Jupiter.color = color.orange
# Solar = [Sun, Mars, Jupiter]
# sphere1 = sphere(pos=Mars.pos)
Earth = sphere(pos=vector(45, 0, 0), radius=1, texture={"file": "Textures\Earth.jpg"})
Sun = sphere(pos=vector(0, 0, 0), radius=10, texture={"file": "Textures\Sun.jpg"})
scene.follow(Earth)



# label1 = label(pos=vec(20, 0, 0), text="Jupiter", xoffset=40, yoffset=60)
# label2 = label(pos=vec(0, 0, 0), text="Sun", xoffset=40, yoffset=60)
# label3 = label(pos=Mars.pos, text="Mars", xoffset=40, yoffset=60)
# ch1 = checkbox(bind=chmass)

Stars = sphere(pos=vector(0, 0, 0), radius=100, texture={"file": "Textures\Galaxy.jpg"})
scene.lights = []
lamp1 = distant_light(pos=vector(0, 0, 0), direction=vector(0, 0, 5))
Sun.emissive = False

lamp2 = local_light(pos=vector(0, 0, 0))
Sun.emissive = True


dx = 0.001  # Шаг расчета для метода Эйлера
# Основной цикл программы
while True:
    pass
    # label1.pos = Jupiter.pos
    # label2.pos = Sun.pos
    # label3.pos = Mars.pos
    # rate(1000)
    # Sun.force = + GForce(Sun, Mars)  # + GForce(Sun, Jupiter)
    # Earth.force = GForce(Earth, Sun) + GForce(Earth, Mars) + GForce(Earth, Jupiter)
    # Mars.force = GForce(Mars, Sun) + GForce(Mars, Jupiter)
    # Jupiter.force = + GForce(Jupiter, Mars)  #GForce(Jupiter, Sun) +


    # Корректируем импульс(исходя из силы притяжения) и координаты(исходя из импульса и массы)
    # Sun.impulse = Sun.impulse + Sun.force*dx
    # # Earth.impulse = Earth.impulse + Earth.force*dx
    # Mars.impulse = Mars.impulse + Mars.force*dx
    # Jupiter.impulse = Jupiter.impulse + Jupiter.force*dx
    # Sun.pos = Sun.pos + Sun.impulse / Sun.mass*dx
    # # Earth.pos = Earth.pos + Earth.impulse / Earth.mass*dx
    # Mars.pos = Mars.pos + Mars.impulse / Mars.mass*dx
    # Jupiter.pos = Jupiter.pos + Jupiter.impulse / Jupiter.mass*dx

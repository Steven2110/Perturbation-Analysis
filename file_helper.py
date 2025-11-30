import numpy as np
import math
import subprocess as sp

from constants import PATH_EXE, PATH_IN, PATH_OUT

class FileHelper:
    def _read_file(self, file_path: str = PATH_OUT):
        f = open(file_path, "r", encoding="cp866")
        lines = f.read()
        f.close()
        return lines
    
    def run_exe_file(self):
        sp.call(PATH_EXE)
        
    def format_scientific(self, num):
        if num == 0.0:
            return "0.00000000000000E+0000"  # Handle zero case separately

        exponent = math.floor(math.log10(abs(num)))  # Find exponent
        mantissa = num / (10**exponent)  # Normalize to 1 digit before decimal
        formatted_str = f"{mantissa:.14f}E{exponent:+05d}"  # Format output

        return formatted_str
    
    def get_coordinate(self, i):
        text = self._read_file().split()
        # print(text)
        index = 39 + 29 * (i - 1)
        result = np.array(list(map(float, text[index:index+3])))
        return result
    
    def configure_file(
        self, 
        n, 
        coordinates, 
        velocities, 
        date_initial, 
        month_initial, 
        year_initial, 
        hour_initial, 
        minute_initial, 
        second_initial, 
        date_final, 
        month_final, 
        year_final, 
        hour_final, 
        minute_final, 
        second_final, 
        t,
        withPerturbation,
        N = 0,
        M = 0,
        moon = 0,
        sun = 0,
        light = 0,
        tides = 0
    ):
        
        f = open(PATH_IN, "w", encoding="cp866")
        
        lines = """"""
        file_header = "1   РЕЖИМ (1 - прогноз; 2 - улучшение орбиты)\n"
        initial_date_header = "{}  {}  {}  {}  {}  {}   Начальная эпоха (TT)\n".format(year_initial, month_initial, date_initial, hour_initial, minute_initial, second_initial)
        number_of_satellite = " {}     Число спутников\n".format(n)
        coordinate_line = "  {}  {}  {}\n"
        velocity_line = "  {}  {}  {}\n"
        prognoz_line = "         ПРОГНОЗ\n"
        initial_date_integration = "{}  {}  {}  {}  {}  {}  Начальный момент прогноза (TT)\n".format(year_initial, month_initial, date_initial, hour_initial, minute_initial, second_initial)
        final_date_integration = "{}  {}  {}  {}  {}  {}  Конечный момент прогноза (TT)\n".format(year_final, month_final, date_final, hour_final, minute_final, second_final)
        another_line = """ {} Шаг выдачи (сек)
1E-3   Ошибка большой полуоси (км)

УЛУЧШЕНИЕ
obsvyb.in  Файл с наблюдениями
5           Число наблюдений
2822.172315  2201.434565  5279.171158  координаты обсерватории (км)
0.10         Точность улучшения (сходимости) (км)
1E-5 1E-8    Вариации начальных координат и скоростей (км и км/c)
0.1        Множитель, улучшающий сходимость
2            Начальные условия (1 - из файла; 2 - вычисляются в программе)
8000        Приблизительный радиус-вектор (км) на момент 1-го наблюдения

ИНТЕГРИРОВАНИЕ
   10.  Постоянный шаг интегрирования (сек; для отриц. параметра)
   19   Порядок интегратора (от 7 до 39 через 4)
   10   Параметр интегратора
 1000   Интервал промежуточных выдач на экран (в шагах интегрирования)

ВОЗМУЩЕНИЯ\n""".format(self.format_scientific(t))
        if withPerturbation:
            geopotential_perturbation = " {}  {}   Гармоники геопотенциала (NM)\n".format(N, M)
            moon_perturbation = "    {}   Луна\n".format(moon)
            sun_perturbation = "    {}   Солнце\n".format(sun)
            light_perturbation = "    {}   Световое давление и ПР эффект\n".format(light)
            tides_line ="    {}   Приливы\n".format(tides)
        else:
            geopotential_perturbation = " {}  {}   Гармоники геопотенциала (NM)\n".format(0, 0)
            moon_perturbation = "    {}   Луна\n".format(0)
            sun_perturbation = "    {}   Солнце\n".format(0)
            light_perturbation = "    {}   Световое давление и ПР эффект\n".format(0)
            tides_line ="    {}   Приливы\n".format(0)
        
        relativistic = """0 0 0   Релятивистские эффекты (Ф_0, Ф_1, Ф_2)\n"""
        rest_of_file = """    0   Атмосфера
100.  Высота сгорания (км)

СПУТНИК
500.   Масса (кг)
0.5   Площадь миделева сечения (м^2)
2.   Коэф-т лобового сопротивления
2.   Коэф-т отражения
"""

        lines += file_header
        lines += initial_date_header
        lines += number_of_satellite

        for i in range(n):
            x = coordinates[i][0]
            y = coordinates[i][1]
            z = coordinates[i][2]
            vx = velocities[i][0]
            vy = velocities[i][1]
            vz = velocities[i][2]
            lines += coordinate_line.format(self.format_scientific(x), self.format_scientific(y), self.format_scientific(z))
            lines += velocity_line.format(self.format_scientific(vx), self.format_scientific(vy), self.format_scientific(vz))

        lines += '\n'
        lines += prognoz_line
        lines += initial_date_integration
        lines += final_date_integration
        lines += another_line
        lines += geopotential_perturbation
        lines += moon_perturbation
        lines += sun_perturbation
        lines += light_perturbation
        lines += relativistic
        lines += tides_line
        lines += rest_of_file
        
        f.write(lines)
        f.close()
        
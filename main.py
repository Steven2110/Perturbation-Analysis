import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

from file_helper import FileHelper
from constants import SATELLITE_NUMBER, N_INTEGRATION

N = 1

final_result = {
    "Comparison": [],
    "Delta r": []
}

fh = FileHelper()
df = pd.read_csv(r'data\calculated_coordinates.csv')

row = df.iloc[SATELLITE_NUMBER]

T = row['T']
initial_coordinates = [[row['x'], row['y'], row['z']]]
initial_velocities = [[row['vx'], row['vy'], row['vz']]]

s = "01-05-2025 11:10:53.000"
start_date = datetime.strptime(s, "%d-%m-%Y %H:%M:%S.%f")
end_date = start_date + timedelta(seconds=T)

year_start = start_date.year
month_start = start_date.month
date_start = start_date.day
hour_start = start_date.hour
minute_start = start_date.minute
second_start = start_date.second + start_date.microsecond /1_000_000

year_end = end_date.year
month_end = end_date.month
date_end = end_date.day
hour_end = end_date.hour
minute_end = end_date.minute
second_end = end_date.second + end_date.microsecond /1_000_000

fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = False,
)

fh.run_exe_file()
non_perturbed_coordinate = fh.get_coordinate(N_INTEGRATION)

# NON - MOON
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 0,
    M = 0,
    moon = 1,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
moon_coordinate = fh.get_coordinate(N_INTEGRATION)

delta_r = np.linalg.norm(np.array(moon_coordinate) - np.array(non_perturbed_coordinate))

final_result["Comparison"].append("Луна")
final_result['Delta r'].append(delta_r)

# NON - SUN
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 0,
    M = 0,
    moon = 0,
    sun = 1,
    light = 0,
    tides = 0
)

fh.run_exe_file()
sun_coordinate = fh.get_coordinate(N_INTEGRATION)

delta_r = np.linalg.norm(np.array(sun_coordinate) - np.array(non_perturbed_coordinate))

final_result["Comparison"].append("Солнце")
final_result['Delta r'].append(delta_r)

# NON - LIGHT PRESSURE
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 0,
    M = 0,
    moon = 0,
    sun = 1,
    light = 0,
    tides = 0
)

fh.run_exe_file()
light_coordinate = fh.get_coordinate(N_INTEGRATION)

delta_r = np.linalg.norm(np.array(light_coordinate) - np.array(non_perturbed_coordinate))

final_result["Comparison"].append("Световое давление и ПР эффект")
final_result['Delta r'].append(delta_r)

# NON - J20
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 2,
    M = 0,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j20_coordinate = fh.get_coordinate(N_INTEGRATION)

delta_r = np.linalg.norm(np.array(j20_coordinate) - np.array(non_perturbed_coordinate))

final_result["Comparison"].append("J20")
final_result['Delta r'].append(delta_r)

# Tides (8 8 + tides - 8 8)
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 8,
    M = 8,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 1
)
fh.run_exe_file()
with_tides_coordinate = fh.get_coordinate(N_INTEGRATION)

fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 8,
    M = 8,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)
fh.run_exe_file()
without_tides_coordinate = fh.get_coordinate(N_INTEGRATION)

delta_r = np.linalg.norm(np.array(with_tides_coordinate) - np.array(without_tides_coordinate))

final_result["Comparison"].append("Приливы (8 8 + приливы - 8 8)")
final_result['Delta r'].append(delta_r)

# NON - ALL
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 8,
    M = 8,
    moon = 1,
    sun = 1,
    light = 1,
    tides = 1
)

fh.run_exe_file()
all_perturbation_coordinate = fh.get_coordinate(N_INTEGRATION)

delta_r = np.linalg.norm(np.array(all_perturbation_coordinate) - np.array(non_perturbed_coordinate))

final_result["Comparison"].append("Все возмущении")
final_result['Delta r'].append(delta_r)

# J20, J22, J33, J44, J55, J66, J77, J88
# J22
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 2,
    M = 2,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j22_coordinate = fh.get_coordinate(N_INTEGRATION)

# J33
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 3,
    M = 3,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j33_coordinate = fh.get_coordinate(N_INTEGRATION)

# J44
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 4,
    M = 4,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j44_coordinate = fh.get_coordinate(N_INTEGRATION)

# J55
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 5,
    M = 5,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j55_coordinate = fh.get_coordinate(N_INTEGRATION)

# J66
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 6,
    M = 6,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j66_coordinate = fh.get_coordinate(N_INTEGRATION)

# J77
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 7,
    M = 7,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j77_coordinate = fh.get_coordinate(N_INTEGRATION)

# J88
fh.configure_file(
    n = N, 
    coordinates = initial_coordinates, 
    velocities = initial_velocities, 
    date_initial = date_start, 
    month_initial = month_start, 
    year_initial = year_start, 
    hour_initial = hour_start, 
    minute_initial = minute_start, 
    second_initial = second_start, 
    date_final = date_end, 
    month_final = month_end, 
    year_final = year_end, 
    hour_final = hour_end, 
    minute_final = minute_end, 
    second_final = second_end, 
    t = T/N_INTEGRATION,
    withPerturbation = True,
    N = 8,
    M = 8,
    moon = 0,
    sun = 0,
    light = 0,
    tides = 0
)

fh.run_exe_file()
j88_coordinate = fh.get_coordinate(N_INTEGRATION)

# J22 - J20
delta_r = np.linalg.norm(np.array(j22_coordinate) - np.array(j20_coordinate))

final_result["Comparison"].append("2 2 – 2 0")
final_result['Delta r'].append(delta_r)

# J33 - J22
delta_r = np.linalg.norm(np.array(j33_coordinate) - np.array(j22_coordinate))

final_result["Comparison"].append("3 3 – 2 2")
final_result['Delta r'].append(delta_r)

# J44 - J33
delta_r = np.linalg.norm(np.array(j44_coordinate) - np.array(j33_coordinate))

final_result["Comparison"].append("4 4 – 3 3")
final_result['Delta r'].append(delta_r)

# J55 - J44
delta_r = np.linalg.norm(np.array(j55_coordinate) - np.array(j44_coordinate))

final_result["Comparison"].append("5 5 – 4 4")
final_result['Delta r'].append(delta_r)

# J66 - J55
delta_r = np.linalg.norm(np.array(j66_coordinate) - np.array(j55_coordinate))

final_result["Comparison"].append("6 6 – 5 5")
final_result['Delta r'].append(delta_r)

# J77 - J66
delta_r = np.linalg.norm(np.array(j77_coordinate) - np.array(j66_coordinate))

final_result["Comparison"].append("7 7 – 6 6")
final_result['Delta r'].append(delta_r)

# J88 - J77
delta_r = np.linalg.norm(np.array(j88_coordinate) - np.array(j77_coordinate))

final_result["Comparison"].append("8 8 – 7 7")
final_result['Delta r'].append(delta_r)

final_df = pd.DataFrame(final_result)

x = np.arange(1, len(final_df) + 1)
y = final_df["Delta r"].values

fig, ax = plt.subplots(figsize=(8, 5))

# Bar chart
ax.bar(x, y)

# Logarithmic Y scale
ax.set_yscale("log")

# Axis labels
ax.set_xlabel("ВФ")
ax.set_ylabel(r"$\Delta r$")   # LaTeX for delta r

# X ticks 1..N
ax.set_xticks(x)
ax.set_xticklabels(x)

# Legend text: "1 - Луна", "2 - Солнце", ...
legend_lines = [f"{i} - {name}" for i, name in zip(x, final_df["Comparison"])]
legend_text = "\n".join(legend_lines)

# Put it in the legend as one block of text
ax.legend([legend_text], title="Обозначения", loc="upper right", fontsize=8)

plt.tight_layout()
plt.show()
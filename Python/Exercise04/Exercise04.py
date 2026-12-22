kelvin_temps = [288.15, 290.0, 291.5, 292.0, 293.15, 294.0, 295.25, 296.0, 297.5, 299.15]

for k in kelvin_temps:
    celsius = k - 273.15
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{k:.2f} K  ->  {celsius:.2f} °C  |  {fahrenheit:.2f} °F")
datos_meteorologicos = {
    1967: [54, 25.5, 128, 156.1, 207.1, 314.5, 217.5, 240.1, 109.1, 77.5, 280.2, 51.1],
    1977: [0, 35, 85, 107, 82.1, 224, 430.5, 144, 339.5, 192, 401.5, 88],
    1987: [27, 55, 71.9, 77.4, 139.1, 81.7, 82.6, 130.5, 78.8, 102.6, 57.4, 63.1],
    1997: [79.6, 59.7, 38.8, 81, 111.4, 83.9, 201.8, 108.1, 57.9, 73, 77.5, 5],
    2007: [0, 32.7, 96.4, 128.2, 88.3, 223.7, 57.9, 128.2, 58.5, 147.8, 77.3, 127.2],
    2017: [119.1, 57.8, 210.7, 66.6, 170.8, 189.5, 190, 132.8, 52.2, 140.4, 92.7, 102.5]
}

meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']

print("promedio anual por año:")
for año, precipitaciones in datos_meteorologicos.items():
    suma_anual = 0
    for precipitacion in precipitaciones:
        suma_anual += precipitacion
    promedio_anual = suma_anual / len(precipitaciones)
    print(f"   {año}: {promedio_anual:.2f} mm")

print("\npromedio mensual de cada mes:")
promedios_mensuales = []
for mes in range(12):
    suma_mensual = 0
    contador = 0
    for año, precipitaciones in datos_meteorologicos.items():
        suma_mensual += precipitaciones[mes]
        contador += 1
    promedio_mensual = suma_mensual / contador
    promedios_mensuales.append(promedio_mensual)
    print(f"   {meses[mes]}: {promedio_mensual:.2f} mm")

print("\nmenor precipitacion:")
menor_precipitacion = float('inf')
mes_menor = -1
año_menor = -1

for año, precipitaciones in datos_meteorologicos.items():
    for mes, precip in enumerate(precipitaciones):
        if precip < menor_precipitacion:
            menor_precipitacion = precip
            mes_menor = mes
            año_menor = año

print(f"   {meses[mes_menor]} de {año_menor}: {menor_precipitacion} mm")

print("\naño más lluvioso:")
año_mas_lluvioso = -1
max_total_anual = 0

for año, precipitaciones in datos_meteorologicos.items():
    total_anual = 0
    for precip in precipitaciones:
        total_anual += precip
    
    if total_anual > max_total_anual:
        max_total_anual = total_anual
        año_mas_lluvioso = año

print(f"   {año_mas_lluvioso}: {max_total_anual:.2f} mm")

print("\nmes más lluvioso:")
mes_mas_lluvioso = -1
max_promedio_mensual = 0

for mes, promedio in enumerate(promedios_mensuales):
    if promedio > max_promedio_mensual:
        max_promedio_mensual = promedio
        mes_mas_lluvioso = mes

print(f"   {meses[mes_mas_lluvioso]}: {max_promedio_mensual:.2f} mm")
from datetime import datetime

while True:
    print("\n--- CONTROL DE ALMACÉN ---")
    print("1. Registrar transferencia pendiente")
    print("2. Registrar préstamo de envases")
    print("3. Registrar lista de compras")
    print("4. Control de ganancias pollo")
    print("5. Control de ganancias de supremas")
    print("6. Control de ganancias del dia:cierre de caja")
    print("7. Ganancia total del mes")
    print("8, Salir del programa")
    
    opcion = input("Seleccione una opción: ")
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if opcion == "1":
        nombre = input("Nombre del deudor: ")
        monto = input("Monto que debe: ")
        with open("transferencias.txt", "a") as f:
            f.write(f"[{ahora}] Nombre: {nombre}, Monto: {monto}\n")
        print(f"Registrado: {nombre} debe ${monto}")
        
    elif opcion == "2":
        nombre_e = input("Nombre del cliente: ")
        cantidad = int(input("Cantidad de envases: "))
        with open("envases.txt", "a") as f:
            f.write(f"[{ahora}] Cliente: {nombre_e}, Cantidad: {cantidad}\n")
        print(f"Registrado: {nombre_e} se llevó {cantidad} envases")

    elif opcion == "3":
        cantidad_1 = int(input("Ingrese la cantidad: "))
        producto = input("Nombre del producto: ")
        with open("lista_compras.txt", "a") as f:
            f.write(f"[{ahora}] Producto: {producto}, Cantidad: {cantidad_1}\n")
        print(f"Registrado: {producto} comprar {cantidad_1}")

    elif opcion == "4":
        print("\n--- CÁLCULO DE DESPIECE Y RENTABILIDAD ---")
        try:
            # 1. ENTRADA DE DATOS
            peso_bruto = float(input("Peso total del cajón (ej: 20): "))
            kg_trozado = float(input("KG obtenidos de trozado: "))
            kg_pechuga = float(input("KG obtenidos de pechuga: "))
            costo_cajon = float(input("Costo pagado por el cajón $: "))
            
            # 2. CÁLCULOS DE COSTO REAL
            total_limpio = kg_trozado + kg_pechuga
            merma_kg = peso_bruto - total_limpio
            costo_promedio_limpio = costo_cajon / total_limpio
            costo_real_pechuga = costo_promedio_limpio * 1.20
            costo_real_trozado = (costo_cajon - (costo_real_pechuga * kg_pechuga)) / kg_trozado

            # --- PASO 1: MOSTRAR COSTOS ---
            print(f"\n--- 1. ANÁLISIS DE COSTOS (AL COSTO) ---")
            print(f"Costo real Pechuga: ${costo_real_pechuga:.2f}")
            print(f"Costo real Trozado: ${costo_real_trozado:.2f}")
            print(f"Merma total: {merma_kg:.2f} kg")
            print("-" * 40)

            # --- PASO 2: PEDIR GANANCIAS ---
            print("\n--- 2. APLICACIÓN DE GANANCIAS ---")
            m_pechuga = float(input("¿% ganancia para PECHUGA? (ej: 40): "))
            m_trozado = float(input("¿% ganancia para TROZADO? (ej: 30): "))
            
            # 3. CÁLCULO PROYECTADO
            v_pechuga = costo_real_pechuga * (1 + (m_pechuga / 100))
            v_trozado = costo_real_trozado * (1 + (m_trozado / 100))
            
            ingreso_total = (v_pechuga * kg_pechuga) + (v_trozado * kg_trozado)
            ganancia_limpia = ingreso_total - costo_cajon

            # --- PASO 3: MOSTRAR RENTABILIDAD ---
            print(f"\n--- 3. RESULTADOS DE RENTABILIDAD ---")
            print(f"PRECIO VENTA PECHUGA: ${v_pechuga:.2f}")
            print(f"PRECIO VENTA TROZADO: ${v_trozado:.2f}")
            print("-" * 40)
            print(f"DINERO TOTAL A COBRAR:   ${ingreso_total:.2f}")
            print(f"COSTO DEL CAJÓN:         ${costo_cajon:.2f}")
            print(f"GANANCIA LIMPIA FINAL:   ${ganancia_limpia:.2f} <---")
            print("-" * 40)
            
            with open("produccion_pollo.txt", "a") as f:
                f.write(f"[{ahora}] Costo: ${costo_cajon} | Ganancia: ${ganancia_limpia:.2f}\n")
                
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error en los datos: {e}")
    
    elif opcion == "5":
        print("\n--- CÁLCULO DE PRODUCCIÓN DE SUPREMAS (PESO REAL) ---")
        try:
            # 1. Ingreso de Datos de Insumos
            kg_pechuga_usada = float(input("Cantidad de KG de pechuga a transformar: "))
            costo_kg_pechuga = float(input("Costo real de 1 KG de pechuga (según Opción 4): $"))
            
            gasto_pan = float(input("Gastos totales en Pan Rallado $: "))
            gasto_batter = float(input("Gastos totales en Batter/Huevo/Condimentos $: "))
            
            # 2. Ingreso del Peso Final Real (Balanza)
            peso_final_real = float(input("PESO TOTAL de las supremas terminadas (en balanza): "))
            
            # 3. Análisis de Costos
            costo_total_carne = kg_pechuga_usada * costo_kg_pechuga
            costo_total_produccion = costo_total_carne + gasto_pan + gasto_batter
            
            # El costo por kilo se divide por lo que pesaste al final
            costo_por_kg_suprema = costo_total_produccion / peso_final_real
            
            # Cálculo de rendimiento técnico
            rendimiento = (peso_final_real / kg_pechuga_usada) * 100
            
            print(f"\n--- 1. ANÁLISIS DE COSTO POR BALANZA ---")
            print(f"Rendimiento de producción: {rendimiento:.1f}%")
            print(f"Costo total invertido: ${costo_total_produccion:.2f}")
            print(f"COSTO REAL por KG de Suprema: ${costo_por_kg_suprema:.2f}")
            print("-" * 40)
            
            # 4. Aplicación de Margen de Ganancia
            margen_s = float(input("¿% de ganancia para las SUPREMAS? (ej: 40): "))
            
            precio_venta_suprema = costo_por_kg_suprema * (1 + (margen_s / 100))
            ingreso_total = precio_venta_suprema * peso_final_real
            ganancia_limpia = ingreso_total - costo_total_produccion
            
            # 5. RESULTADOS FINALES
            print(f"\n--- 2. RESULTADOS DE VENTA ---")
            print(f"PRECIO DE VENTA SUGERIDO (KG): ${precio_venta_suprema:.2f}")
            print(f"---------------------------------------------")
            print(f"TOTAL A COBRAR (Venta completa): ${ingreso_total:.2f}")
            print(f"GANANCIA LIMPIA FINAL:           ${ganancia_limpia:.2f}")
            print(f"---------------------------------------------")
            
            # Registro histórico
            with open("produccion_supremas.txt", "a") as f:
                f.write(f"[{ahora}] Insumo: {kg_pechuga_usada}kg -> Final: {peso_final_real}kg | Ganancia: ${ganancia_limpia:.2f}\n")

        except ValueError:
            print("Error: Use números y punto para decimales.")
        except ZeroDivisionError:
            print("Error: Los pesos no pueden ser cero.")
    elif opcion == "6":
        print("Sistema de ganancia del dia<---")
        ganancia_total = int(input("Ingrese la ganancia total del dia: "))
        venta_bebidas = int(input("Ingrese la ganancia del dia de bebidas: "))
        venta_alimentos = int(input("Ingrese la ganancia total del dia en alimentos: "))
        bebidas_porcentaje = float(input("Ingrese el porcentaje de ganancia de bebidas: "))
        alimentos_pocentaje =float(input("Ingrese el porcentaje de ganancias de alimentos: "))

        divisor_b = 1 + (bebidas_porcentaje / 100)
        divisor_a = 1 + (alimentos_pocentaje / 100)        
        limpio_alimentos = venta_alimentos - (venta_alimentos/ divisor_a)
        limpio_bebidas = venta_bebidas - (venta_bebidas/ divisor_b)
        limpio_dia = limpio_alimentos + limpio_bebidas
        # Paso 3: Mostrar los resultados en pantalla
        print(f"\n--- DESGLOSE DE GANANCIA LIMPIA ---")
        print(f"Bebidas: ${limpio_bebidas:.2f}")
        print(f"Alimentos: ${limpio_alimentos:.2f}")
        print("-" * 30)
        print(f"GANANCIA REAL TOTAL: ${limpio_dia:.2f}")
        # Registro en archivo de texto
        with open("historial_ganancias.txt", "a") as f:
            f.write(f"[{ahora}] CAJA: ${venta_bebidas + venta_alimentos:.2f} | LIMPIO: ${limpio_dia:.2f}\n")
        
        print("\n[!] Registro guardado en 'historial_ganancias.txt'")
    elif opcion == "7":   
        print("\n--- CALCULANDO TOTALES DEL ARCHIVO ---")
        total_acumulado = 0    
        try:
            with open("historial_ganancias.txt", "r") as f:
                for linea in f:
                    partes = linea.split("$")
                    if len(partes) >= 3:
                        monto_limpio = partes[2].strip() 
                        total_acumulado = total_acumulado + float(monto_limpio)

            # Estos prints deben tener la misma sangría que el 'with'
            print("-" * 30)
            print(f"LA GANANCIA TOTAL ACUMULADA ES: ${total_acumulado:.2f}")
            print("-" * 30)
            
        except FileNotFoundError:
            print("\n[!] Aún no existe el archivo de registros.")

    # Este ELIF debe estar exactamente debajo del ELIF de la opción 7
    elif opcion == "8":
        print("Saliendo...")
        break
# TABLA DE VERDAD - ANÁLISIS DEL CIRCUITO LÓGICO

def analizar_circuito(A, B, C, D):
    """
    Analiza el circuito lógico basado en el diagrama proporcionado
    """
    
    # Siguiendo el diagrama paso a paso:
    
    # Primera fila de compuertas (de izquierda a derecha)
    not_B = not B  # Inversor en la entrada B
    nand1 = not (A and not_B)  # NAND entre A y NOT B
    
    # Segunda fila
    or1 = B or C or D  # OR de tres entradas: B, C, D
    not_or1 = not or1  # Inversor después del OR
    and1 = A and not_or1 and not D  # AND entre A, NOT(B+C+D), y NOT D
    nor1 = not and1  # NOR (que es NOT del AND anterior)
    
    # Tercera fila - XOR entre nand1 y C
    xor1 = (nand1 and not C) or (not nand1 and C)
    
    # Cuarta fila - AND entre xor1, nor1 y D
    and2 = xor1 and nor1 and D
    
    # Quinta fila - AND entre A, C y D
    and3 = A and C and D
    
    # Sexta fila - XNOR entre and2 y nor1
    xnor1 = (and2 and nor1) or (not and2 and not nor1)
    
    # Compuerta final - NAND entre and3 y xnor1
    F = not (and3 and xnor1)
    
    return {
        'not_B': not_B,
        'nand1': nand1, 
        'or1': or1,
        'not_or1': not_or1,
        'and1': and1,
        'nor1': nor1,
        'xor1': xor1,
        'and2': and2,
        'and3': and3,
        'xnor1': xnor1,
        'F': F
    }

def imprimir_tabla_completa():
    """Imprime la tabla de verdad completa con todos los nodos intermedios"""
    
    print("=" * 120)
    print("TABLA DE VERDAD COMPLETA - CIRCUITO LÓGICO")
    print("=" * 120)
    
    # Encabezados
    headers = ["A", "B", "C", "D", "¬B", "NAND1", "OR1", "¬OR1", "AND1", "NOR1", "XOR1", "AND2", "AND3", "XNOR1", "F"]
    header_line = "|"
    separator_line = "|"
    
    for header in headers:
        if len(header) <= 5:
            header_line += f" {header:^5} |"
            separator_line += "-------|"
        else:
            header_line += f" {header:^6} |"  
            separator_line += "--------|"
    
    print(header_line)
    print(separator_line)
    
    # Generar todas las combinaciones
    for A in [False, True]:
        for B in [False, True]:
            for C in [False, True]:
                for D in [False, True]:
                    resultados = analizar_circuito(A, B, C, D)
                    
                    # Crear fila con todos los valores
                    fila = f"| {int(A):^5} | {int(B):^5} | {int(C):^5} | {int(D):^5} |"
                    fila += f" {int(resultados['not_B']):^5} | {int(resultados['nand1']):^5} |"
                    fila += f" {int(resultados['or1']):^5} | {int(resultados['not_or1']):^5} |"
                    fila += f" {int(resultados['and1']):^5} | {int(resultados['nor1']):^5} |"
                    fila += f" {int(resultados['xor1']):^5} | {int(resultados['and2']):^5} |"
                    fila += f" {int(resultados['and3']):^5} | {int(resultados['xnor1']):^5} |"
                    fila += f" {int(resultados['F']):^5} |"
                    
                    print(fila)
    
    print("=" * 120)

def imprimir_tabla_simplificada():
    """Imprime solo las entradas y la salida final"""
    
    print("\n" + "=" * 40)
    print("TABLA DE VERDAD SIMPLIFICADA")
    print("=" * 40)
    print("| A | B | C | D |  F  |")
    print("|---|---|---|---|-----|")
    
    for A in [False, True]:
        for B in [False, True]:
            for C in [False, True]:
                for D in [False, True]:
                    resultado = analizar_circuito(A, B, C, D)
                    F = resultado['F']
                    print(f"| {int(A)} | {int(B)} | {int(C)} | {int(D)} |  {int(F)}  |")
    
    print("=" * 40)


def simplificar_ecuacion():
    """Intenta simplificar la ecuación usando álgebra booleana"""
    print("\nSIMPLIFICACIÓN POR ÁLGEBRA BOOLEANA:")
    print("=" * 45)
    
    # Analizar la tabla de verdad para encontrar la forma canónica
    print("Analizando tabla de verdad...")
    
    # Obtener minterms (donde F = 1)
    minterms = []
    for i, A in enumerate([False, True]):
        for j, B in enumerate([False, True]):
            for k, C in enumerate([False, True]):
                for l, D in enumerate([False, True]):
                    resultado = analizar_circuito(A, B, C, D)
                    if resultado['F']:  # Si F = 1
                        minterm_num = i*8 + j*4 + k*2 + l
                        minterm_str = f"{'A' if A else '¬A'}·{'B' if B else '¬B'}·{'C' if C else '¬C'}·{'D' if D else '¬D'}"
                        minterms.append((minterm_num, minterm_str))
    
    print(f"\nMinterms (donde F = 1): {len(minterms)} términos")
    for num, term in minterms:
        print(f"m{num}: {term}")
    
    if minterms:
        print(f"\nForma canónica (Suma de Productos):")
        minterm_numbers = [str(num) for num, _ in minterms]
        print(f"F = Σm({', '.join(minterm_numbers)})")
        
        print(f"\nExpresión expandida:")
        print("F = " + " + ".join([term for _, term in minterms]))
    else:
        print("F = 0 (siempre falso)")

def obtener_karnaugh():
    """Genera el mapa de Karnaugh para simplificación"""
    print("\nMAPA DE KARNAUGH (4 variables):")
    print("=" * 40)
    print("     CD")
    print("AB   00  01  11  10")
    print("   ┌────┬───┬───┬───┐")
    
    # Generar mapa K
    karnaugh_map = {}
    for A in [False, True]:
        for B in [False, True]:
            for C in [False, True]:
                for D in [False, True]:
                    resultado = analizar_circuito(A, B, C, D)
                    ab = f"{int(A)}{int(B)}"
                    cd = f"{int(C)}{int(D)}"
                    karnaugh_map[(ab, cd)] = int(resultado['F'])
    
    # Orden específico para Karnaugh
    ab_order = ['00', '01', '11', '10']
    cd_order = ['00', '01', '11', '10']
    
    for ab in ab_order:
        line = f"{ab} │"
        for cd in cd_order:
            value = karnaugh_map.get((ab, cd), 0)
            line += f" {value}  │"
        print(line)
        if ab != '10':
            print("   ├────┼───┼───┼───┤")
    print("   └────┴───┴───┴───┘")

# EJECUTAR EL PROGRAMA
if __name__ == "__main__":
    imprimir_tabla_completa()
    imprimir_tabla_simplificada()
    simplificar_ecuacion()
    obtener_karnaugh()

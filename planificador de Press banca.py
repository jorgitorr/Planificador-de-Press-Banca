def redondear_peso(peso, incremento=2.5):
    return round(peso / incremento) * incremento


def plan_banca(rm_actual, rm_objetivo):
    print("\nPLANIFICACIÓN DE BANCA (6 SEMANAS)")
    print(f"RM actual: {rm_actual} kg")
    print(f"RM objetivo: {rm_objetivo} kg\n")

    print("=== DÍA DE FUERZA ===")
    fuerza = [
        (1, 0.75, "5x5"),
        (2, 0.80, "4x4"),
        (3, 0.85, "3x3"),
        (4, 0.90, "2x2"),
        (5, 0.65, "5x4"),
        (6, 1.00, "1x1"),
    ]

    for semana, porcentaje, reps in fuerza:
        peso = redondear_peso(rm_objetivo * porcentaje)
        print(f"Semana {semana}: {reps} @ {int(porcentaje*100)}% → {peso} kg")

    print("\n--- Aproximaciones (Semana 6) ---")
    print(f"Aprox. 1: 75% → {redondear_peso(rm_objetivo * 0.75)} kg")
    print(f"Aprox. 2: 90% → {redondear_peso(rm_objetivo * 0.90)} kg")
    print(f"RM Máx: 100% → {rm_objetivo} kg")

    print("\n=== DÍA DE HIPERTROFIA ===")
    hipertrofia = [
        (1, 0.60, "3x12"),
        (2, 0.65, "4x10"),
        (3, 0.70, "3x8"),
        (4, 0.70, "4x8"),
        (5, 0.60, "2x10"),
        (6, 0.70, "3x10"),
    ]

    for semana, porcentaje, reps in hipertrofia:
        peso = redondear_peso(rm_objetivo * porcentaje)
        print(f"Semana {semana}: {reps} @ {int(porcentaje*100)}% → {peso} kg")


if __name__ == "__main__":
    rm_actual = float(input("Introduce tu RM actual (kg): "))
    rm_objetivo = float(input("Introduce tu RM objetivo (kg): "))

    plan_banca(rm_actual, rm_objetivo)
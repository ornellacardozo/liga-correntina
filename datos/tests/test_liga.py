from liga import cargar, goles_por_fecha, posiciones


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_el_equipo_ganador_queda_primero_con_tres_puntos():
    tabla = posiciones(cargar())

    assert tabla[0] == ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4)


def test_ca2_un_equipo_con_dos_empates_suma_dos_puntos():
    tabla = posiciones(cargar())

    assert ("boca", 2, 0, 2, 0, 3, 3, 0, 2) in tabla


def test_ca3_los_partidos_sin_jugar_no_cuentan_en_pj_ni_goles():
    tabla = posiciones(cargar())

    assert ("mandiyu", 2, 1, 1, 0, 2, 1, 1, 4) in tabla


def test_ca4_el_empate_en_puntos_se_desempata_por_diferencia_de_gol_y_goles_a_favor():
    tabla = posiciones(cargar())

    assert tabla[0][0] == "boca-unidos"
    assert tabla[1][0] == "sportivo"
    assert tabla[2][0] == "camba-cua"
    assert tabla[3][0] == "mandiyu"

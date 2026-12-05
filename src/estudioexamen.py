
# Ejercicio 1
#def obten_torneos(partidos):
    #torneos = set()
    #for p in partidos:
        #torneos.add(p.tournament)
    #return torneos

def obten_torneos(partidos):
    return { p.tournament for p in partidos}

# Ejercicio 2
def busca_partido_con_mas_goles(partidos, torneo):
    return max((p for p in partidos if p.tournament == torneo), key=lambda p: p.home_score + p.away_score, default = None)


# Ejercicio 3
def busca_ultimos_partidos_de_seleccion(partidos, seleccion):
    partidos_jugados = sorted((p for p in partidos if juega(p, seleccion)), key = lambda p: p.date)
    return partidos_jugados[-5:]


# Ejercicio 4
def calcula_goles_marcados(partidos, seleccion):
    return sum(goles_a_favor(p, seleccion) for p in partidos if juega(p, seleccion))     # sum() no aadmite lambda

# Ejercicio 5
def calcula_goles_marcados_2(partidos, seleccion):
    return sum(map(lambda p : goles_a_favor(p, seleccion), filter(lambda p : juega(p, seleccion), partidos)))


# Ejercicio 6
def ha_ganado_todos(partidos, seleccion, torneo, año):
    return all(goles_a_favor(p, seleccion) > goles_en_contra(p, seleccion) for p in partidos if (p.tournament == torneo and juega(p, seleccion) and p.date.year == año))     
# igual que sum(), all() no permite lambda por lo que lo q de normal iria detras del lambda hay que ponerlo al principio, en este caso: goles_a_favor(p, seleccion) > goles_en_contra(p, seleccion)

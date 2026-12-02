"""Búsqueda Y/O acotada: todas las ramas se consideran, sin probabilidades."""
from dataclasses import dataclass, replace, asdict
from functools import lru_cache
from .conocimiento import GRAFO_BIOLOGIA, PREGUNTAS_DB, BANCO
NODOS = tuple(GRAFO_BIOLOGIA)

@dataclass(frozen=True)
class Estado:
    dominados: tuple = ()
    errores: tuple = ()  # pares (concepto, misconception)
    intentos: tuple = (0,)*len(NODOS)
    evidencia: tuple = (0,)*len(NODOS)
    presupuesto: int = 24
    puntaje: int = 0
    ultima: tuple = ("",)*len(NODOS)
    usadas: tuple = ()
    pendientes: tuple = ()
    rachas_error: tuple = (0,)*len(NODOS)

@dataclass(frozen=True)
class Accion:
    nodo: str
    tipo: str
    indice: int = 0


def acciones(s):
    if s.presupuesto <= 0: return ()
    result = []
    for i,n in enumerate(NODOS):
        if n in s.dominados or not set(GRAFO_BIOLOGIA[n]['dependencias']) <= set(s.dominados): continue
        tipos = ('pregunta',) if not s.intentos[i] or s.evidencia[i] or s.ultima[i]=='ayuda_ok' else (('refuerzo',) if s.ultima[i]=='pista_error' else ('pista','refuerzo'))
        if s.intentos[i] >= len(BANCO[n]) or s.rachas_error[i]>=6: continue
        if s.rachas_error[i]>=3: tipos=('ejemplo','refuerzo')
        elif s.rachas_error[i]>=1 and s.ultima[i]!='ayuda_ok': tipos=('pista','refuerzo','ejemplo')
        disponibles=[j for j,q in enumerate(BANCO[n]) if q['id'] not in s.usadas]
        objetivos={tema for nodo,tema in s.pendientes if nodo==n}
        pertinentes=[j for j in disponibles if BANCO[n][j]['tema'] in objetivos]
        # Priorizar temas pendientes que todavía pueden verificarse sin ayuda.
        candidatos=(pertinentes or disponibles)[:1]
        if not candidatos: continue
        for j in candidatos:
            tema=BANCO[n][j]['tema']
            restantes=sum(BANCO[n][k]['tema']==tema for k in disponibles)
            elegibles=('pregunta',) if restantes==1 and tema in objetivos else tipos
            result.extend(Accion(n,t,j) for t in elegibles)
    return tuple(result)


def resultados(a):
    return tuple(o['letra'] for o in BANCO[a.nodo][a.indice]['opciones'])


def transicion(s,a,letra):
    if a not in acciones(s) or letra not in resultados(a): raise ValueError('Acción o percepción inválida')
    i=NODOS.index(a.nodo); op=next(o for o in BANCO[a.nodo][a.indice]['opciones'] if o['letra']==letra)
    intentos=list(s.intentos); intentos[i]+=1; evidencia=list(s.evidencia); errores=set(s.errores); dominados=set(s.dominados); puntos=s.puntaje
    q=BANCO[a.nodo][a.indice]; pendientes=set(s.pendientes)
    ultima=list(s.ultima); rachas=list(s.rachas_error)
    rachas[i]=0 if op['es_correcta'] else rachas[i]+1
    ultima[i]=('pregunta_ok' if a.tipo=='pregunta' else 'ayuda_ok') if op['es_correcta'] else a.tipo+'_error'
    if op['es_correcta']:
        if a.tipo=='pregunta':
            evidencia[i]+=1
            pendientes.discard((a.nodo,q['tema']))
            errores={e for e in errores if not (e[0]==a.nodo and e[1].startswith(q['tema']+'|'))}
        if evidencia[i]>=1 and not any(n==a.nodo for n,t in pendientes):
            dominados.add(a.nodo); puntos+=puntaje_intento(intentos[i])
    else:
        evidencia[i]=0; errores.add((a.nodo,q['tema']+'|'+op['misconception_id'])); pendientes.add((a.nodo,q['tema']))
    return Estado(tuple(sorted(dominados)),tuple(sorted(errores)),tuple(intentos),tuple(evidencia),s.presupuesto-1,puntos,tuple(ultima),s.usadas+(q['id'],),tuple(sorted(pendientes)),tuple(rachas))


def puntaje_intento(n):
    return {1:100,2:70,3:40}.get(n,15) if n>0 else 0

def motivo_fin(s):
    if meta(s): return 'meta'
    if s.presupuesto<=0: return 'presupuesto_agotado'
    if not acciones(s): return 'sin_acciones_validas: requisitos, errores persistentes o banco agotado'
    return 'en_curso'

def meta(s): return len(s.dominados)==len(NODOS)


def heuristica(s):
    bloqueados = set()
    for i,n in enumerate(NODOS):
        if n in s.dominados: continue
        restantes=[q for q in BANCO[n] if q['id'] not in s.usadas]
        temas={t for nodo,t in s.pendientes if nodo==n}
        if s.rachas_error[i]>=6 or not restantes or not temas <= {q['tema'] for q in restantes}:
            bloqueados.add(n)
    for n in NODOS:
        if n not in s.dominados and bloqueados.intersection(GRAFO_BIOLOGIA[n]['dependencias']): bloqueados.add(n)
    riesgo=sum(max(0,r-2) for i,r in enumerate(s.rachas_error) if NODOS[i] not in s.dominados)
    return 10*len(s.dominados)+2*sum(s.evidencia)-len(s.errores)-4*len(bloqueados)-riesgo


def planificar(s, profundidad=3):
    """OR elige alternativa; AND exige cobertura de todos los perceptos.
    Si no hay plan fuerte, ordena planes parciales por peor hoja, mejor hoja
    y menor costo de intervención. No es utilidad esperada ni garantía de éxito.
    """
    if profundidad<1: raise ValueError('Profundidad positiva requerida')
    visitas=0
    @lru_cache(None)
    def or_node(st,d):
        nonlocal visitas
        visitas+=1
        if meta(st) or d==0 or not acciones(st):
            h=heuristica(st); return (int(meta(st)),h,h,0), {'terminal': 'meta' if meta(st) else 'corte', 'estado':asdict(st)}
        opciones=[]
        for a in acciones(st):
            score,ramas=and_node(st,a,d)
            opciones.append((score,a,ramas))
        score,a,ramas=max(opciones,key=lambda x:x[0])
        return score,{'accion':asdict(a),'ramas':ramas,'alternativas':[{'accion':asdict(x[1]),'criterio':x[0]} for x in opciones]}
    def and_node(st,a,d):
        nonlocal visitas
        visitas+=1
        hijos={o:or_node(transicion(st,a,o),d-1) for o in resultados(a)}
        scores=[v[0] for v in hijos.values()]
        # Preferencia explícita por intervención breve en caso de empate.
        costo={'pregunta':0,'pista':1,'refuerzo':2,'ejemplo':3}[a.tipo]
        return (min(x[0] for x in scores),min(x[1] for x in scores),max(x[2] for x in scores),min(x[3] for x in scores)-costo), {o:v[1] for o,v in hijos.items()}
    score,plan=or_node(s,min(profundidad,s.presupuesto))
    return {'plan':plan,'criterio':score,'nodos_explorados':visitas,'plan_fuerte':bool(score[0]),'justificacion':'Plan fuerte' if score[0] else 'Plan parcial Y/O: cobertura de todos los resultados; orden lexicográfico por peor hoja, mejor hoja y costo.'}

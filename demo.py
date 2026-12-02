"""Demostración interactiva de BioTutor con el mismo Expectimax que la web."""
import json
from dataclasses import asdict
from pathlib import Path
from time import perf_counter
from uuid import uuid4

from agente.conocimiento import BANCO
from agente.expectimax import planificar_expectimax
from agente.motor import Estado, Accion, acciones, transicion, meta, motivo_fin


def main():
    s = Estado()
    pasos = []
    ruta = Path('trazas') / f'demo_{uuid4().hex}.json'
    ruta.parent.mkdir(exist_ok=True)
    motivo = motivo_fin(s)

    def guardar():
        tmp = ruta.with_suffix('.tmp')
        tmp.write_text(json.dumps({'pasos': pasos, 'estado_final': asdict(s),
                                   'motivo': motivo}, ensure_ascii=False, indent=2), encoding='utf-8')
        tmp.replace(ruta)

    guardar()
    print('BioTutor | Expectimax | profundidad 3')
    try:
        while acciones(s) and not meta(s):
            inicio = perf_counter()
            d = planificar_expectimax(s, 3)
            d['segundos_decision'] = perf_counter() - inicio
            a = Accion(**d['plan']['accion'])
            q = BANCO[a.nodo][a.indice]
            print(f'\nConcepto: {a.nodo} | Intervención: {a.tipo} | Pregunta: {q["id"]}')
            print(f'Dominados: {len(s.dominados)}/{len(s.intentos)} | Puntaje: {s.puntaje}/600 | Presupuesto: {s.presupuesto}')
            print('Estado interno:', json.dumps(asdict(s), ensure_ascii=False))
            print(d['justificacion'])
            print(f'Utilidad esperada: {d["utilidad_esperada"]:.3f} | Nodos: {d["nodos_explorados"]} | Tiempo: {d["segundos_decision"]:.4f} s')
            for alt in d['plan']['alternativas']:
                print('Alternativa:', alt['accion'], f'U={alt["utilidad"]:.3f}')
            if a.tipo != 'pregunta':
                print(q['pistas'][{'pista': 1, 'ejemplo': 2, 'refuerzo': 3}[a.tipo]])
            print(q['enunciado'])
            for o in q['opciones']:
                print(o['letra'], o['texto'])
            while True:
                r = input('Respuesta A/B/C/D: ').strip().upper()
                if r in ('A', 'B', 'C', 'D'):
                    break
                print('Entrada inválida. No consume presupuesto.')
            correcta = next(o for o in q['opciones'] if o['es_correcta'])
            nuevo = transicion(s, a, r)
            pasos.append({'estado_previo': asdict(s), 'decision': d, 'percepto': r,
                          'estado_posterior': asdict(nuevo)})
            print(('Correcto. ' if r == correcta['letra'] else 'Incorrecto. ') + correcta['texto'].rstrip('.') + '. ' + q['pistas'][3])
            print('Puntos ganados:', nuevo.puntaje - s.puntaje)
            s = nuevo
            motivo = motivo_fin(s)
            guardar()
    except (KeyboardInterrupt, EOFError):
        motivo = 'interrumpida'
        print('\nSesión interrumpida.')
    guardar()
    print('Meta alcanzada' if meta(s) else 'Sesión incompleta', '| Conceptos pendientes:', len(s.intentos)-len(s.dominados), '| Puntaje:', s.puntaje)
    print('Motivo:', motivo, '| Presupuesto restante:', s.presupuesto)
    print('Traza:', ruta)


if __name__ == '__main__':
    main()

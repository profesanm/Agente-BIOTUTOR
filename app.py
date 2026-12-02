"""Interfaz local Flask: utiliza exclusivamente el motor compartido."""
from flask import Flask, jsonify, request, render_template
from agente.motor import Estado, Accion, acciones, transicion, motivo_fin
from agente.conocimiento import BANCO
from agente.expectimax import planificar_expectimax
from time import perf_counter
from dataclasses import asdict
from pathlib import Path
from uuid import uuid4
from threading import RLock
import json
app=Flask(__name__)
sesiones={}
lock=RLock()
TRAZAS=Path('trazas')

def guardar(sid, ses):
    TRAZAS.mkdir(exist_ok=True)
    p=TRAZAS/f'web_{sid}.json'; tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps({'pasos':ses['pasos'],'estado_final':asdict(ses['estado']),'motivo':motivo_fin(ses['estado'])},ensure_ascii=False,indent=2),encoding='utf8'); tmp.replace(p)

def mensaje(s,a):
    from agente.motor import NODOS
    i=NODOS.index(a.nodo)
    tema=a.nodo.replace('_',' ').lower()
    if a.tipo=='pregunta':
        return ('Comprobaré tu comprensión sin ayuda: ' if s.intentos[i] else 'Evaluaré un concepto habilitado: ')+tema+'.'
    return {'pista':'Te ofreceré una pista para orientar tu razonamiento.','refuerzo':'Revisaremos una explicación del concepto.','ejemplo':'Intentaremos una explicación alternativa ante las dificultades.'}[a.tipo]+' Tema: '+tema+'.'

def presentar(sid,ses):
    s=ses['estado']; motivo=motivo_fin(s)
    d={'sid':sid,'estado':asdict(s),'motivo':motivo,'pregunta':None,'token':None,'justificacion': 'Has completado los seis conceptos.' if motivo=='meta' else 'La sesión ha terminado.' if motivo!='en_curso' else '', 'detalle_tecnico':motivo}
    if acciones(s):
        inicio=perf_counter(); plan=planificar_expectimax(s,3); plan["segundos_decision"]=perf_counter()-inicio; a=Accion(**plan['plan']['accion']); q=BANCO[a.nodo][a.indice]; token=uuid4().hex
        ses.update(plan=plan,accion=a,token=token)
        d.update(token=token,tipo=a.tipo,pregunta={'id':q['id'],'enunciado':q['enunciado'],'opciones':[{'letra':o['letra'],'texto':o['texto']} for o in q['opciones']]},ayuda='' if a.tipo=='pregunta' else q['pistas'][{'pista':1,'ejemplo':2,'refuerzo':3}[a.tipo]],justificacion=mensaje(s,a),detalle_tecnico=f"{a.tipo}: {a.nodo}. {plan['justificacion']} Nodos: {plan['nodos_explorados']}. Profundidad: {plan['profundidad']}. Utilidad esperada: {plan['utilidad_esperada']:.3f}. Tiempo: {plan['segundos_decision']:.4f} s. Alternativas: {plan['plan']['alternativas']}")
    else: ses.update(token=None,accion=None)
    return d

@app.get('/')
def index(): return render_template('index.html')

@app.post('/api/iniciar')
def iniciar():
    with lock:
        sid=uuid4().hex; ses={'estado':Estado(),'pasos':[]}; sesiones[sid]=ses; guardar(sid,ses); return jsonify(presentar(sid,ses))

@app.post('/api/responder')
def responder():
    data=request.get_json(silent=True)
    if not isinstance(data,dict) or not all(isinstance(data.get(k),str) for k in ('sid','token','letra')) or data['letra'] not in ('A','B','C','D'): return jsonify(error='Entrada inválida'),400
    with lock:
        sid=data['sid']; ses=sesiones.get(sid)
        if not ses or ses.get('token')!=data['token'] or ses.get('accion') is None: return jsonify(error='Sesión o turno inválido'),409
        s=ses['estado']; a=ses['accion']; r=data['letra']; q=BANCO[a.nodo][a.indice]; correcta=next(o for o in q['opciones'] if o['es_correcta']); ok=r==correcta['letra']; nuevo=transicion(s,a,r)
        ses['pasos'].append({'estado_previo':asdict(s),'decision':ses['plan'],'percepto':r,'estado_posterior':asdict(nuevo)}); ses['estado']=nuevo; ses['token']=None; guardar(sid,ses)
        d=presentar(sid,ses); d.update(correcta=ok,puntos_ganados=nuevo.puntaje-s.puntaje,feedback=('Correcto. ' if ok else 'Incorrecto. ')+correcta['texto'].rstrip('.')+'. '+q['pistas'][3]); return jsonify(d)

if __name__=='__main__': app.run(host='127.0.0.1',port=5000,debug=False)

"""Experimento sintético pareado; no estima aprendizaje humano."""
import argparse, csv, json, random, time, statistics as st, hashlib
from pathlib import Path
from dataclasses import asdict
from agente.motor import Estado, Accion, acciones, transicion, motivo_fin, NODOS, heuristica
from agente.conocimiento import BANCO
from agente.expectimax import planificar_expectimax
ARCH=('fijo','reactivo','expectimax_1','expectimax')

def rng(*args):
    return random.Random(int.from_bytes(hashlib.sha256(str(args).encode()).digest()[:8],'big'))

def escenario(i):
    r=rng(20261129,i); perfil=i%5
    base=(.2,.4,.6,.8,.45)[perfil]
    return {n:max(.05,min(.95,base+r.uniform(-.2,.2))) for n in NODOS}

def episodio(i,arch, presupuesto=24):
    k=escenario(i); inicial=k.copy(); temas={(n,q["tema"]) for n in NODOS for q in BANCO[n]}; errores={key for key in sorted(temas) if rng(i,"error",*key).random() < (1-k[key[0]])*.65}; errores_iniciales=errores.copy(); s=Estado(presupuesto=presupuesto); pasos=[]; visitas=0; tiempo=0
    for t in range(presupuesto):
        disponibles=acciones(s)
        if arch=='fijo':
            if t>=presupuesto: break
            n=NODOS[t%6]; a=Accion(n,'pregunta',t//6); d=None
        else:
            if not disponibles: break
            start=time.perf_counter()
            if arch in ('expectimax','expectimax_1'):
                d=planificar_expectimax(s,3 if arch=='expectimax' else 1); a=Accion(**d['plan']['accion']); visitas+=d['nodos_explorados']
            else:
                d=None; a=disponibles[0]
            tiempo+=time.perf_counter()-start
        q=BANCO[a.nodo][a.indice]; correcta=next(o['letra'] for o in q['opciones'] if o['es_correcta']); r=rng(i,t,a.nodo)
        clave=(a.nodo,q["tema"]); error_previo=clave in errores; antes=k[a.nodo]; ayuda={'pregunta':0,'pista':.12,'refuerzo':.20,'ejemplo':.25}[a.tipo]
        p=.25+.75*min(.98,antes+ayuda-(.20 if error_previo else 0)); letra=correcta if r.random()<p else r.choice([l for l in 'ABCD' if l!=correcta])
        # Supuestos sintéticos, comunes a todas las políticas; feedback posterior incluso en pipeline.
        tasa={'pregunta':.08,'pista':.12,'refuerzo':.16,'ejemplo':.20}[a.tipo]
        # Mismo modelo para todas las políticas; supuestos no calibrados.
        tasa *= 1.0 if letra==correcta else .65
        k[a.nodo]=antes+(1-antes)*tasa
        if error_previo and rng(i,t,a.nodo,'correccion').random() < {'pregunta':.12,'pista':.20,'refuerzo':.30,'ejemplo':.30}[a.tipo]:
            errores.discard(clave)
        nuevo=transicion(s,a,letra) if arch!='fijo' else s
        pasos.append(dict(accion=asdict(a),pregunta=q['id'],respuesta=letra,correcta=letra==correcta,error_tematico_previo=error_previo,error_tematico_posterior=clave in errores,conocimiento_previo=antes,conocimiento_posterior=k[a.nodo],estado_previo=asdict(s) if arch!='fijo' else None,estado_posterior=asdict(nuevo) if arch!='fijo' else None,decision=d)); s=nuevo
    # Instrumento sintético independiente: cinco ítems virtuales por concepto, sin ayuda ni feedback.
    def examen(ks, es):
        items=[(n,t) for n in NODOS for t in sorted({q['tema'] for q in BANCO[n]}) for _ in range(5)]
        return 100*sum(rng(i,'examen',j).random()<.25+.75*max(0,ks[n]-(.20 if (n,t) in es else 0)) for j,(n,t) in enumerate(items))/len(items)
    fila=dict(escenario=i,perfil=i%5,arquitectura=arch,pretest=examen(inicial,errores_iniciales),posttest=examen(k,errores),errores_iniciales=len(errores_iniciales),errores_corregidos=len(errores_iniciales-errores),errores_restantes=len(errores),interacciones=len(pasos),dominio=len(s.dominados)/6*100 if arch!='fijo' else None,puntaje=s.puntaje if arch!='fijo' else None,nodos=visitas,segundos_decision=tiempo,ganancia_latente=st.mean(k[n]-inicial[n] for n in NODOS))
    return fila,dict(resumen=fila,estado_final=asdict(s) if arch!='fijo' else None,motivo=motivo_fin(s) if arch!='fijo' else 'secuencia_fija',pasos=pasos)

def guardar_csv(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--fase',choices=['desarrollo','reservada'],default='desarrollo'); p.add_argument('--limite',type=int); p.add_argument('--presupuesto',type=int,choices=range(1,25),default=24); p.add_argument('--salida',default='resultados_finales'); args=p.parse_args(); ids=list(range(70) if args.fase=='desarrollo' else range(70,100)); ids=ids[:args.limite] if args.limite else ids
    out=Path(args.salida)/f'presupuesto_{args.presupuesto}'/args.fase; out.mkdir(parents=True,exist_ok=True); traces=out/'trazas'; traces.mkdir(exist_ok=True); rows=[]
    for i in ids:
        for arch in ARCH:
            row,trace=episodio(i,arch,args.presupuesto); rows.append(row); (traces/f'{i}_{arch}.json').write_text(json.dumps(trace,ensure_ascii=False),encoding='utf-8')
        print('Escenario',i,'completado',flush=True)
    guardar_csv(out/'episodios.csv',rows); resumen=[]
    for a in ARCH:
        rr=[r for r in rows if r['arquitectura']==a]; v=[r['posttest'] for r in rr]; resumen.append(dict(arquitectura=a,n=len(v),posttest_media=st.mean(v),posttest_sd=st.stdev(v) if len(v)>1 else 0,interacciones_media=st.mean(r['interacciones'] for r in rr),errores_corregidos_media=st.mean(r['errores_corregidos'] for r in rr),ganancia_posttest_media=st.mean(r['posttest']-r['pretest'] for r in rr)))
    guardar_csv(out/'tabla_principal.csv',resumen); stats=[]
    for a in ARCH[:-1]:
        diff=[next(r['posttest'] for r in rows if r['escenario']==i and r['arquitectura']=='expectimax')-next(r['posttest'] for r in rows if r['escenario']==i and r['arquitectura']==a) for i in ids]; obs=st.mean(diff); r=rng('permutacion',a); pval=(1+sum(st.mean(x*r.choice((-1,1)) for x in diff)>=obs-1e-10 for _ in range(9999)))/10000; boot=sorted(st.mean(r.choices(diff,k=len(diff))) for _ in range(2000)); stats.append(dict(comparacion=a,diferencia_pp=obs,p_unilateral=pval,ic95_bootstrap=[boot[50],boot[1949]],dz=obs/st.stdev(diff) if len(diff)>1 and st.stdev(diff)>0 else None))
    prev=0
    for j,x in enumerate(sorted(stats,key=lambda x:x['p_unilateral'])):
        prev=max(prev,min(1,(len(stats)-j)*x['p_unilateral'])); x['p_holm']=prev
    (out/'estadistica.json').write_text(json.dumps(stats,indent=2),encoding='utf-8'); print(resumen); print(stats)
if __name__=='__main__': main()

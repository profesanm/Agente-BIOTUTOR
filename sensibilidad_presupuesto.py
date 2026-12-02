"""Análisis exploratorio posterior a la evaluación reservada; IDs 100–129."""
import argparse, json, statistics as st
from pathlib import Path
from evaluacion_agente import ARCH, episodio, guardar_csv

def main():
    p=argparse.ArgumentParser(); p.add_argument('--limite',type=int,default=30); p.add_argument('--salida',default='resultados_sensibilidad'); a=p.parse_args()
    if not 1<=a.limite<=30: p.error('limite debe estar entre 1 y 30')
    out=Path(a.salida); out.mkdir(parents=True,exist_ok=True)
    rows=[]; resumen=[]
    for b in (12,18,24):
        dest=out/f'presupuesto_{b}'; dest.mkdir(exist_ok=True); tr=dest/'trazas'; tr.mkdir(exist_ok=True)
        rr=[]
        for i in range(100,100+a.limite):
            for arch in ARCH:
                row,trace=episodio(i,arch,b); row['presupuesto']=b; row['motivo']=trace['motivo']; rr.append(row)
                (tr/f'{i}_{arch}.json').write_text(json.dumps(trace,ensure_ascii=False),encoding='utf-8')
            print(f'Presupuesto {b}, escenario {i} completado',flush=True)
        guardar_csv(dest/'episodios.csv',rr); rows.extend(rr)
        for arch in ARCH:
            g=[r for r in rr if r['arquitectura']==arch]; v=[r['posttest'] for r in g]
            resumen.append(dict(presupuesto=b,arquitectura=arch,n=len(g),posttest_media=st.mean(v),posttest_sd=st.stdev(v) if len(v)>1 else 0,ganancia_media=st.mean(r['posttest']-r['pretest'] for r in g),interacciones_media=st.mean(r['interacciones'] for r in g),errores_corregidos_media=st.mean(r['errores_corregidos'] for r in g),meta=sum(r['motivo']=='meta' for r in g),diferencia_vs_fijo=st.mean(r['posttest']-next(x['posttest'] for x in rr if x['escenario']==r['escenario'] and x['arquitectura']=='fijo') for r in g)))
    guardar_csv(out/'episodios.csv',rows); guardar_csv(out/'tabla_sensibilidad.csv',resumen)
    print(json.dumps(resumen,ensure_ascii=False,indent=2))
if __name__=='__main__': main()

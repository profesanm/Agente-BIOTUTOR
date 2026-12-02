"""Protocolo complementario prospectivo: utilidad neta, sin cambiar el motor."""
import argparse, json, statistics as st
from pathlib import Path
from evaluacion_agente import episodio, guardar_csv, rng

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--salida',default='resultados_agencia_complementaria'); args=parser.parse_args(); out=Path(args.salida); out.mkdir(exist_ok=False); (out/'trazas').mkdir()
    rows=[]; dif=[]
    for i in range(200,230):
        pair=[]
        for a in ('fijo','expectimax'):
            r,t=episodio(i,a); r['utilidad_neta']=r['posttest']-r['pretest']-0.5*r['interacciones']; rows.append(r); pair.append(r['utilidad_neta']); (out/'trazas'/f'{i}_{a}.json').write_text(json.dumps(t,ensure_ascii=False),encoding='utf-8')
        dif.append(pair[1]-pair[0]); print(i,flush=True)
    guardar_csv(out/'episodios.csv',rows)
    obs=st.mean(dif); r=rng('agencia_complementaria',20261129); p=(1+sum(st.mean(x*r.choice((-1,1)) for x in dif)>=obs-1e-10 for _ in range(99999)))/100000
    boot=sorted(st.mean(r.choices(dif,k=len(dif))) for _ in range(10000)); summary=[dict(arquitectura=a,n=30,**{k:st.mean(x[k] for x in rows if x['arquitectura']==a) for k in ('pretest','posttest','interacciones','utilidad_neta')}) for a in ('fijo','expectimax')]; guardar_csv(out/'tabla_agencia.csv',summary)
    result=dict(diferencia=obs,p_unilateral=p,ic95=[boot[250],boot[9749]],dz=obs/st.stdev(dif) if st.stdev(dif) else None); (out/'estadistica.json').write_text(json.dumps(result,indent=2)); print(summary,result)
if __name__=='__main__': main()

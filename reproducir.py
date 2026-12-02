"""Reejecuta los experimentos principales sin sobrescribir evidencia."""
import sys, subprocess
from pathlib import Path
from datetime import datetime

def main():
    root=Path(__file__).resolve().parent
    out=root/'reproducciones'/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    out.mkdir(parents=True)
    for args in [['-m','unittest','discover','-s','tests','-v'],['evaluacion_agente.py','--fase','reservada','--salida',str(out/'principal')],['agencia_complementaria.py','--salida',str(out/'agencia')]]:
        subprocess.run([sys.executable,*args],cwd=root,check=True)
    print('Resultados:',out)
if __name__=='__main__': main()

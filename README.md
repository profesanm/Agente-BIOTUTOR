[README.md](https://github.com/user-attachments/files/35756813/README.md)
# BioTutor — Expectimax
Tutor de integración de sistemas fisiológicos. Agente basado en modelo y utilidad, con metas pedagógicas. Python 3.14; Flask 3.1.2. El estudiante real no fue evaluado: los experimentos usan un simulador sintético.

## Instalación y ejecución (PowerShell)

Ejecutar desde la carpeta raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Reproducir los resultados

Este comando ejecuta las pruebas unitarias y las evaluaciones reservada y complementaria. Guarda los resultados en una carpeta nueva dentro de `reproducciones/`:

```powershell
.\.venv\Scripts\python.exe reproducir.py
```

### Abrir el tutor web

```powershell
.\.venv\Scripts\python.exe app.py
```

Abrir http://127.0.0.1:5000 en el navegador. Para detener el servidor, presionar `Ctrl+C`.

### Ejecutar solo las pruebas unitarias

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Reproducción
`python reproducir.py` ejecuta las pruebas, los 120 episodios reservados y los 60 episodios complementarios; genera tablas CSV, estadísticas JSON y trazas en una carpeta nueva bajo `reproducciones/`. No sobrescribe los resultados originales. Los tiempos de decisión dependen del equipo. Para sensibilidad: `python sensibilidad_presupuesto.py --salida reproducciones/sensibilidad_nueva`. Para desarrollo: `python evaluacion_agente.py --fase desarrollo --salida reproducciones/desarrollo_nuevo`.

## Arquitectura
- `agente/conocimiento.py`: grafo de prerrequisitos y banco de preguntas.
- `agente/motor.py`: estado inmutable, acciones válidas, transiciones, heurística y restricciones. Conserva funciones históricas usadas por pruebas anteriores.
- `agente/expectimax.py`: búsqueda MAX/azar de profundidad 3; probabilidades heurísticas basadas en evidencia y rachas de error, sin acceso al conocimiento latente. Profundidad 1 como ablación.
- `app.py`, `templates/`, `demo.py`: interfaces.
- `evaluacion_agente.py`: simulador y comparación pareada de cuatro políticas.
- `agencia_complementaria.py`: utilidad neta; `sensibilidad_presupuesto.py`: análisis exploratorio.

## Protocolo y resultados
Consultar los tres archivos PROTOCOLO*.md. Escenarios 0–69 desarrollo, 70–99 reservados, 100–129 sensibilidad, 200–229 agencia complementaria. Semillas deterministas derivadas de SHA-256. Los resultados históricos de desarrollo incluyen políticas descartadas. La comparación primaria reservada de postest no confirmó superioridad frente al fijo ni frente a profundidad 1; sí frente al reactivo (Holm 0.0357). La utilidad complementaria U = postest − pretest − 0.5 × interacciones favoreció a Expectimax (diferencia 5.3333; p=0.00001). El costo es normativo y fue elegido después de experimentos previos, antes de los nuevos escenarios. No demuestra equivalencia en postest ni eficacia humana. El fijo consume todo el presupuesto y no usa el estado del motor; la comparación incluye diferencias de terminación y no aísla únicamente la búsqueda.

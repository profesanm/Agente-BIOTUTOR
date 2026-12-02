# Extensión experimental Expectimax
Aplicar sobre V3. No cambia la interfaz web (sigue usando Y/O). El simulador permanece idéntico. La ablación Y/O ahora usa el mismo planificador a profundidad 1. Expectimax usa la misma heurística V3 y penalización aditiva de 0.05 por unidad de costo de intervención. Probabilidad de acierto heurística (2+evidencia)/(4+evidencia+racha de errores), más ajuste por ayuda (0, .10, .15, .20), limitada a [.15,.95]; distractores equiprobables. No es un posterior calibrado. No accede al estado latente. Comparaciones pareadas de Expectimax frente a cinco alternativas, Holm sobre las cinco. Presupuesto máximo común, no exposición idéntica. No ejecutar fase reservada hasta congelar protocolo.

python -m unittest discover -s tests -v
python evaluacion_agente.py --fase desarrollo --limite 5

Salida: resultados_expectimax/presupuesto_24/desarrollo. Los resultados previos se conservan.

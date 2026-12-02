# Prueba complementaria prospectiva de agencia

Se conserva el motor Expectimax y el evaluador original. Los resultados previos motivan esta prueba; no es una confirmación de la hipótesis original de superioridad en postest.

- Escenarios nuevos 200–229, 30 pares, presupuesto máximo 24, semillas del evaluador original. No se usan para ajustar el agente. Se mantiene el protocolo original de 70/30 por separado.
- Métrica primaria complementaria: U = posttest - pretest - 0.5 * interacciones. La penalización de 0.5 puntos porcentuales por intervención es una decisión normativa no calibrada, que debe aceptarse antes de ejecutar; no representa un costo clínico o educativo validado. Se reportan también postest e interacciones por separado.
- H0: diferencia media pareada de U (Expectimax menos fijo) <= 0; H1: > 0. Alfa 0.05; permutación pareada de signos Monte Carlo (99999), IC bootstrap pareado 95% (10000), dz. La prueba de signos permutados presupone intercambiabilidad bajo la hipótesis nula aguda. No se infiere equivalencia en postest.
- Una sola comparación primaria complementaria; no se modifica la corrección Holm de la evaluación original.
- Limitaciones: simulación sintética, políticas con diferentes criterios de terminación, costo elegido tras observar experimentos anteriores; la utilidad no demuestra eficacia humana ni superioridad en aprendizaje aislado. La aceptación como prueba de agencia depende de la pauta docente.

Ejecutar desde la raíz: `python agencia_complementaria.py`. Se guardan 60 trazas, CSV por episodio, tabla y estadística en resultados_agencia_complementaria. No sobrescribe una ejecución anterior. No ejecutar hasta aceptar la métrica.

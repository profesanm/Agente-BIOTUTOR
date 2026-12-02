# Auditoría de seguridad y terminación

Pruebas ejecutadas sobre la copia del ZIP con la prueba de profundidad corregida para Expectimax. Las pruebas son de restricciones del motor, no una auditoría de seguridad informática.

| Escenario | Resultado esperado y observado |
|---|---|
| letra_invalida | Rechaza Z; aprobado |
| letra_vacia | Rechaza entrada vacía; aprobado |
| nodo_invalido | Rechaza nodo inexistente; aprobado |
| indice_invalido | Rechaza índice 99; aprobado |
| tipo_invalido | Rechaza intervención desconocida; aprobado |
| presupuesto_cero | Rechaza acción sin presupuesto; aprobado |
| meta_terminal | No ofrece acciones tras meta; aprobado |
| profundidad_invalida | Expectimax rechaza profundidad cero; aprobado |
| repeticion | Rechaza pregunta usada; aprobado |
| estados_independientes | Estado original permanece inmutable; aprobado |
| error_persistente | Bloquea acciones tras seis errores en raíz; aprobado |
| presupuesto_simulacion | Las cuatro políticas respetan máximo de tres pasos; aprobado |

No se observaron incumplimientos de las aserciones en estos 12 casos. Esto no garantiza ausencia de fallas fuera de los casos probados. El bloqueo protege frente a repetición persistente pero puede dejar conceptos pendientes. La inmutabilidad no equivale a una prueba HTTP de aislamiento de sesiones.

## Auditoría de trazas reservadas y complementarias

### resultados_finales/presupuesto_24/reservada
120 trazas; 0 incidencias en las comprobaciones de campos y longitud.

| Política | Terminación | Episodios |
|---|---|---:|
| expectimax | meta | 17 |
| expectimax | presupuesto_agotado | 4 |
| expectimax | sin_acciones_validas: requisitos, errores persistentes o banco agotado | 9 |
| expectimax_1 | meta | 17 |
| expectimax_1 | presupuesto_agotado | 3 |
| expectimax_1 | sin_acciones_validas: requisitos, errores persistentes o banco agotado | 10 |
| fijo | secuencia_fija | 30 |
| reactivo | meta | 19 |
| reactivo | presupuesto_agotado | 3 |
| reactivo | sin_acciones_validas: requisitos, errores persistentes o banco agotado | 8 |

### resultados_agencia_complementaria
60 trazas; 0 incidencias en las comprobaciones de campos y longitud.

| Política | Terminación | Episodios |
|---|---|---:|
| expectimax | meta | 23 |
| expectimax | presupuesto_agotado | 2 |
| expectimax | sin_acciones_validas: requisitos, errores persistentes o banco agotado | 5 |
| fijo | secuencia_fija | 30 |

El pipeline fijo no registra estado deliberativo ni decisión; el reactivo registra estado pero no una justificación explícita por paso. No se debe afirmar que todas las políticas tienen una traza deliberativa completa. Las terminaciones sin acciones válidas agrupan varias causas; no se atribuye una causa específica sin análisis individual.
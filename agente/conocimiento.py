GRAFO_BIOLOGIA = {
    "Nutrientes_Absorcion_Transporte": {
        "sistema": "Digestivo -> Circulatorio",
        "dependencias": []
    },
    "Oxigeno_Respiracion_Celular": {
        "sistema": "Respiratorio -> Circulatorio -> Células",
        "dependencias": ["Nutrientes_Absorcion_Transporte"]
    },
    "Eliminacion_CO2_Pulmones": {
        "sistema": "Células -> Circulatorio -> Respiratorio",
        "dependencias": ["Oxigeno_Respiracion_Celular"]
    },
    "Coordinacion_Cardiorrespiratoria": {
        "sistema": "Integración Circulatorio-Respiratorio",
        "dependencias": ["Eliminacion_CO2_Pulmones"]
    },
    "Transporte_Simultaneo_Sangre": {
        "sistema": "Biofísica del Plasma y Hemoglobina",
        "dependencias": ["Coordinacion_Cardiorrespiratoria"]
    },
    "Diferencia_Respiracion_Pulmonar_Celular": {
        "sistema": "Integración Macroscópica vs Mitocondrial",
        "dependencias": ["Transporte_Simultaneo_Sangre"]
    }
}

PREGUNTAS_DB = {
    "Nutrientes_Absorcion_Transporte": {
        "id": "P1",
        "enunciado": "Durante el almuerzo consumes un plato rico en carbohidratos. Tras ser degradados a glucosa en el intestino delgado, ¿cómo llega este nutriente a las células de tus músculos?",
        "opciones": [
            {"letra": "A",
             "texto": "La glucosa es absorbida por los capilares sanguíneos del intestino y el sistema circulatorio la transporta hasta los músculos.",
             "es_correcta": True, "misconception_id": None},
            {"letra": "B",
             "texto": "La glucosa viaja desde el intestino a través del aire inhalado hacia los músculos.",
             "es_correcta": False, "misconception_id": "M3"},
            {"letra": "C",
             "texto": "El sistema digestivo almacena la glucosa en los pulmones y desde allí se distribuye.",
             "es_correcta": False, "misconception_id": "M2"},
            {"letra": "D", "texto": "La glucosa permanece en el tubo digestivo y no necesita llegar a otros órganos.",
             "es_correcta": False, "misconception_id": "M0"}
        ],
        "pistas": {
            1: "Recuerda que las células musculares están lejos del intestino. ¿Qué sistema de transporte continuo llega a todo tu cuerpo?",
            2: "El intestino delgado está rodeado de microscópicos vasos sanguíneos. Observa cómo se conectan la absorción intestinal y la sangre.",
            3: "La glucosa pasa directamente del intestino a los vasos capilares sanguíneos, los cuales la transportan hacia los tejidos."
        }
    },
    "Oxigeno_Respiracion_Celular": {
        "id": "P2",
        "enunciado": "Un estudiante afirma: 'El oxígeno que inhalamos solo sirve para inflar los pulmones y no tiene nada que ver con los alimentos'. ¿Por qué es incorrecta?",
        "opciones": [
            {"letra": "A",
             "texto": "Porque el oxígeno se transforma en glucosa dentro de los pulmones sin intervención de la sangre.",
             "es_correcta": False, "misconception_id": "M2"},
            {"letra": "B",
             "texto": "Porque el oxígeno es transportado por la sangre hacia las células para reaccionar con la glucosa y liberar energía (ATP).",
             "es_correcta": True, "misconception_id": None},
            {"letra": "C",
             "texto": "Porque la respiración pulmonar es el único proceso del cuerpo que genera energía por sí solo.",
             "es_correcta": False, "misconception_id": "M1"},
            {"letra": "D", "texto": "Es una afirmación correcta, los alimentos y el oxígeno no interactúan.",
             "es_correcta": False, "misconception_id": "M0"}
        ],
        "pistas": {
            1: "Piensa en qué necesitan las células para 'quemar' el combustible (glucosa) que obtuviste de la digestión.",
            2: "El sistema respiratorio capta O₂, el circulatorio lo distribuye y las células lo combinan con los nutrientes. ¿Qué producen juntos?",
            3: "La sangre lleva el O₂ a las células donde ocurre la respiración celular: la glucosa se combina con el O₂ para liberar energía (ATP)."
        }
    },
    "Eliminacion_CO2_Pulmones": {
        "id": "P3",
        "enunciado": "Durante una carrera de educación física, tus células musculares producen dióxido de carbono (CO₂). ¿Cómo colaboran los sistemas circulatorio y respiratorio para eliminarlo?",
        "opciones": [
            {"letra": "A", "texto": "El sistema digestivo absorbe el CO₂ de la sangre y lo destruye en el estómago.",
             "es_correcta": False, "misconception_id": "M2"},
            {"letra": "B",
             "texto": "El CO₂ viaja directamente desde los músculos atravesando la piel hasta salir al aire.",
             "es_correcta": False, "misconception_id": "M3"},
            {"letra": "C",
             "texto": "La sangre recoge el CO₂ de los músculos y lo lleva a los pulmones, donde pasa a los alvéolos para ser exhalado.",
             "es_correcta": True, "misconception_id": None},
            {"letra": "D", "texto": "El CO₂ se transforma en oxígeno dentro del corazón antes de volver a utilizarse.",
             "es_correcta": False, "misconception_id": "M4"}
        ],
        "pistas": {
            1: "El desecho se genera en las piernas, pero sale por la boca/nariz. ¿Qué fluido interno actúa como puente de retorno?",
            2: "La sangre capta el CO₂ en los tejidos y viaja hacia los pulmones. ¿Qué sucede en los alvéolos durante la exhalación?",
            3: "La sangre transporta el CO₂ hasta los vasos capilares del pulmón, donde el gas cruza hacia los alvéolos para ser expulsado."
        }
    },
    "Coordinacion_Cardiorrespiratoria": {
        "id": "P4",
        "enunciado": "Durante la clase de educación física, notas que tu ritmo cardíaco y tu frecuencia respiratoria aumentan al mismo tiempo. ¿Por qué responden de forma coordinada?",
        "opciones": [
            {"letra": "A",
             "texto": "Porque el corazón necesita bombear sangre más rápido para entregar el O₂ extra que captan los pulmones y retirar el CO₂ de los músculos.",
             "es_correcta": True, "misconception_id": None},
            {"letra": "B",
             "texto": "Porque el aire inhalado entra directamente al corazón para enfriar la sangre durante el ejercicio.",
             "es_correcta": False, "misconception_id": "M3"},
            {"letra": "C",
             "texto": "Porque los pulmones se encargan de producir más sangre para alimentar a los músculos activados.",
             "es_correcta": False, "misconception_id": "M2"},
            {"letra": "D",
             "texto": "No hay coordinación; el corazón acelera por susto y los pulmones respiran más rápido por casualidad.",
             "es_correcta": False, "misconception_id": "M0"}
        ],
        "pistas": {
            1: "Piensa en lo que tus músculos están consumiendo rápidamente (combustible + gas) y produciendo como desecho mientras corres.",
            2: "Los pulmones ingresan más O₂, mientras que la sangre debe circular a mayor velocidad para transportarlo a los tejidos musculares.",
            3: "Al hacer ejercicio, las células musculares consumen más O₂ y generan más CO₂. Para responder a esta demanda, el sistema respiratorio aumenta la entrada de aire y el circulatorio acelera el bombeo de sangre."
        }
    },
    "Transporte_Simultaneo_Sangre": {
        "id": "P5",
        "enunciado": "Un estudiante piensa que la sangre solo puede transportar una cosa a la vez: o lleva oxígeno o lleva alimentos digestivos. ¿Cómo funciona realmente el transporte sanguíneo?",
        "opciones": [
            {"letra": "A", "texto": "La sangre arterial solo lleva alimentos y la sangre venosa solo lleva oxígeno.",
             "es_correcta": False, "misconception_id": "M4"},
            {"letra": "B",
             "texto": "La sangre transporta simultáneamente nutrientes disueltos en el plasma y oxígeno unido a los glóbulos rojos.",
             "es_correcta": True, "misconception_id": None},
            {"letra": "C",
             "texto": "Los nutrientes destruyen el oxígeno si viajan juntos en la sangre, por lo que viajan en momentos separados.",
             "es_correcta": False, "misconception_id": "M0"},
            {"letra": "D",
             "texto": "El sistema circulatorio solo transporta gases; los nutrientes viajan por los nervios.",
             "es_correcta": False, "misconception_id": "M3"}
        ],
        "pistas": {
            1: "Recuerda los dos componentes principales de la sangre: una parte líquida (plasma) y células especializadas (glóbulos rojos).",
            2: "Los nutrientes absorbidos en el intestino se disuelven en el plasma, mientras que el O₂ se une a los glóbulos rojos.",
            3: "La sangre transporta ambas cosas a la vez porque la glucosa y aminoácidos viajan disueltos en el agua del plasma, mientras que el oxígeno viaja atrapado dentro de la hemoglobina de los glóbulos rojos."
        }
    },
    "Diferencia_Respiracion_Pulmonar_Celular": {
        "id": "P6",
        "enunciado": "¿Cuál es la diferencia fundamental entre la respiración pulmonar y la respiración celular?",
        "opciones": [
            {"letra": "A",
             "texto": "Son exactamente el mismo proceso, solo que uno ocurre en el pecho y el otro en la cabeza.",
             "es_correcta": False, "misconception_id": "M1"},
            {"letra": "B",
             "texto": "La respiración pulmonar es el intercambio mecánico de gases con el aire, mientras que la celular ocurre en la mitocondria para producir energía (ATP).",
             "es_correcta": True, "misconception_id": None},
            {"letra": "C",
             "texto": "La respiración pulmonar produce glucosa y la respiración celular destruye el agua del cuerpo.",
             "es_correcta": False, "misconception_id": "M2"},
            {"letra": "D",
             "texto": "La respiración celular ocurre solo al dormir y la pulmonar cuando estamos despiertos.",
             "es_correcta": False, "misconception_id": "M0"}
        ],
        "pistas": {
            1: "Distingue entre la entrada/salida de aire en el órgano (pulmón) y la transformación química interna a nivel microscópico (célula).",
            2: "Los pulmones solo mueven gases entre el aire y la sangre; las mitocondrias de las células usan ese O₂ para quemar nutrientes.",
            3: "La respiración pulmonar capta O₂ y expulsa CO₂ del cuerpo. La respiración celular es la reacción metabólica donde la glucosa y el O₂ se combinan en la mitocondria para generar ATP (energía)."
        }
    }
}



# Banco de tutoría: original más nueve variantes por concepto.
VARIANTES = [[('¿Dónde se absorbe principalmente la glucosa?', 'Intestino delgado', 'Estómago', 'Pulmones', 'Corazón'), ('¿Qué transporta la glucosa hacia los músculos?', 'Sangre', 'Aire inhalado', 'Nervios', 'Saliva'), ('¿Qué efecto tiene el daño de las vellosidades intestinales?', 'Menor absorción de nutrientes', 'Mayor captación pulmonar de oxígeno', 'Mayor producción de sangre', 'Mayor ventilación'), ('¿Qué función cumple la digestión de carbohidratos?', 'Obtener moléculas absorbibles', 'Bombear sangre', 'Captar oxígeno', 'Eliminar CO₂'), ('¿Qué sucede con la glucosa después de atravesar el epitelio intestinal?', 'Entra en la circulación sanguínea', 'Entra en los alvéolos', 'Viaja por neuronas', 'Permanece en la luz intestinal'), ('¿Qué limita una circulación deficiente hacia un músculo?', 'La entrega de nutrientes', 'La digestión en la boca', 'La entrada de aire nasal', 'La formación de saliva'), ('¿Por qué son importantes los capilares intestinales?', 'Reciben nutrientes absorbidos', 'Producen alimentos', 'Digieren proteínas', 'Ventilan los pulmones'), ('¿Cómo llega un aminoácido absorbido a un tejido distante?', 'Mediante la circulación', 'Por el aire', 'Por el tubo digestivo hasta el tejido', 'Por impulsos eléctricos'), ('¿Qué secuencia representa el suministro de glucosa?', 'Digestión, absorción, circulación', 'Circulación, ventilación, digestión', 'Ventilación, absorción, exhalación', 'Exhalación, digestión, ventilación')], [('¿Qué gas necesitan las células para la respiración aeróbica?', 'Oxígeno', 'Helio', 'Nitrógeno', 'Argón'), ('¿Qué molécula proporciona energía utilizable a la célula?', 'ATP', 'Hemoglobina', 'CO₂', 'Agua'), ('¿Cómo llega el oxígeno alveolar a un músculo?', 'Por la sangre', 'Por el intestino', 'Por los nervios', 'Por la piel'), ('¿Qué ocurre si disminuye mucho el oxígeno disponible?', 'Se limita la producción aeróbica de ATP', 'Aumenta siempre la producción aeróbica', 'Se detiene la digestión mecánica inmediatamente', 'Se produce oxígeno en el músculo'), ('¿Qué orgánulo participa principalmente en la producción aeróbica de ATP?', 'Mitocondria', 'Núcleo', 'Ribosoma', 'Lisosoma'), ('¿Qué sustancias se utilizan en la respiración aeróbica de la glucosa?', 'Glucosa y oxígeno', 'ATP y helio', 'CO₂ y nitrógeno', 'Agua y argón'), ('¿Por qué necesita oxígeno un músculo activo?', 'Para sostener la producción aeróbica de ATP', 'Para almacenar aire', 'Para fabricar alimentos en el pulmón', 'Para producir sangre'), ('¿Qué conecta la captación pulmonar de oxígeno con su uso celular?', 'Circulación sanguínea', 'Digestión gástrica', 'Salivación', 'Excreción cutánea'), ('¿Qué productos genera la oxidación completa de glucosa?', 'CO₂ y agua, con obtención de energía', 'Oxígeno y glucosa', 'Nitrógeno y proteínas', 'Hemoglobina y oxígeno')], [('¿Dónde se genera CO₂ durante la respiración celular?', 'En las células', 'En el aire exterior', 'En la boca exclusivamente', 'En los huesos exclusivamente'), ('¿Qué transporta CO₂ desde los tejidos?', 'Sangre', 'Alimentos', 'Nervios', 'Aire del intestino'), ('¿Hacia dónde pasa el CO₂ desde los capilares pulmonares?', 'Alvéolos', 'Estómago', 'Vellosidades intestinales', 'Huesos'), ('¿Qué movimiento expulsa CO₂ al exterior?', 'Espiración', 'Inspiración', 'Deglución', 'Masticación'), ('¿Qué sucede si disminuye mucho la ventilación alveolar?', 'Puede acumularse CO₂', 'Desaparece todo el CO₂', 'El corazón transforma CO₂ en oxígeno', 'Se detiene toda producción celular de CO₂'), ('¿En qué forma viaja gran parte del CO₂ sanguíneo?', 'Bicarbonato', 'Glucosa', 'Oxígeno', 'ATP'), ('¿Qué órgano permite eliminar CO₂ hacia el aire?', 'Pulmones', 'Estómago', 'Bazo', 'Páncreas'), ('¿Qué recorrido sigue el CO₂ muscular?', 'Tejido, sangre, pulmones, exterior', 'Tejido, intestino, exterior', 'Pulmón, músculo, estómago', 'Tejido, nervios, piel'), ('¿Por qué aumenta la eliminación de CO₂ durante ejercicio intenso?', 'Aumenta la producción metabólica de CO₂', 'Los pulmones fabrican glucosa', 'El aire se convierte en sangre', 'El corazón crea oxígeno')], [('¿Qué órgano impulsa la sangre hacia los tejidos?', 'Corazón', 'Pulmón', 'Estómago', 'Intestino'), ('¿Qué función tienen los pulmones durante el ejercicio?', 'Intercambiar gases con la sangre', 'Bombear sangre sistémica', 'Digerir glucosa', 'Producir ATP para todos los tejidos'), ('¿Por qué aumenta el flujo sanguíneo muscular durante ejercicio?', 'Para responder a la demanda metabólica', 'Para almacenar aire', 'Para impedir la llegada de oxígeno', 'Para detener el metabolismo'), ('¿Qué ocurre si aumenta la ventilación pero no llega suficiente sangre al músculo?', 'La entrega de oxígeno puede seguir limitada', 'El músculo recibe aire directamente', 'La sangre deja de ser necesaria', 'El músculo produce oxígeno'), ('¿Qué variable aumenta habitualmente al correr?', 'Frecuencia cardíaca', 'Longitud intestinal', 'Número de pulmones', 'Cantidad de huesos'), ('¿Qué intercambio ocurre en los capilares pulmonares?', 'Entrada de O₂ a sangre y salida de CO₂', 'Entrada de glucosa al aire', 'Salida de sangre al exterior', 'Producción de alimentos'), ('¿Qué permite recuperar el ritmo habitual tras descansar?', 'Disminución de la demanda metabólica', 'Desaparición de la sangre', 'Cese de toda respiración celular', 'Cierre permanente de alvéolos'), ('¿Cómo cooperan corazón y pulmones?', 'Intercambio gaseoso y distribución sanguínea', 'Ambos digieren alimentos', 'Ambos producen glucosa', 'Ambos almacenan aire'), ('¿Qué necesita un músculo durante actividad sostenida?', 'Aporte de oxígeno y retirada de CO₂', 'Solo aire en el estómago', 'Ausencia de circulación', 'Solo producción pulmonar de ATP')], [('¿Dónde viaja principalmente la glucosa sanguínea?', 'Disuelta en plasma', 'En el aire alveolar', 'En el núcleo de eritrocitos', 'En los nervios'), ('¿Qué proteína transporta la mayor parte del oxígeno sanguíneo?', 'Hemoglobina', 'Amilasa', 'Colágeno', 'Insulina'), ('¿Qué células contienen hemoglobina?', 'Glóbulos rojos', 'Neuronas', 'Células intestinales', 'Plaquetas'), ('¿Puede la sangre llevar glucosa y oxígeno simultáneamente?', 'Sí, mediante componentes distintos', 'No, deben alternarse', 'Solo durante el sueño', 'Solo en el estómago'), ('¿Qué consecuencia puede tener una hemoglobina muy baja?', 'Menor capacidad de transporte de oxígeno', 'Ausencia total de glucosa plasmática', 'Mayor digestión pulmonar', 'Mayor número de alvéolos'), ('¿Qué componente líquido transporta solutos?', 'Plasma', 'Esmalte', 'Cartílago', 'Aire'), ('¿Qué puede entregar un capilar muscular?', 'Oxígeno y nutrientes', 'Solo aire', 'Solo impulsos nerviosos', 'Solo saliva'), ('¿Qué distingue una arteria de una vena?', 'Dirección del flujo respecto del corazón', 'Presencia exclusiva de glucosa', 'Ausencia universal de oxígeno', 'Presencia exclusiva de plasma'), ('¿Qué transporta la sangre además de nutrientes y oxígeno?', 'Desechos metabólicos como CO₂', 'Aire sin disolver exclusivamente', 'Alimentos sólidos intactos', 'Impulsos nerviosos exclusivamente')], [('¿Dónde ocurre el intercambio gaseoso pulmonar?', 'Alvéolos', 'Mitocondrias', 'Estómago', 'Núcleo'), ('¿Dónde comienza la degradación celular de glucosa por glucólisis?', 'Citoplasma', 'Alvéolo', 'Plasma sanguíneo', 'Estómago'), ('¿Qué proceso permite obtener ATP a partir de nutrientes?', 'Respiración celular', 'Ventilación pulmonar', 'Deglución', 'Masticación'), ('¿Qué proceso mueve aire hacia dentro y fuera del pulmón?', 'Ventilación', 'Glucólisis', 'Absorción intestinal', 'Circulación'), ('¿Ocurre respiración celular mientras dormimos?', 'Sí, las células siguen necesitando energía', 'No, solo al correr', 'No, solo al comer', 'Solo en los pulmones'), ('¿Qué relación existe entre respiración pulmonar y celular?', 'La primera facilita el aporte de O₂ usado por la segunda', 'Son idénticas', 'La celular produce aire inhalado', 'No tienen relación'), ('¿Qué ocurre si una célula recibe oxígeno pero no dispone de combustible utilizable?', 'Se limita la obtención de energía a partir de ese combustible', 'La ventilación produce ATP directamente', 'El oxígeno se convierte en glucosa automáticamente', 'La célula no necesita energía'), ('¿Qué escala distingue ambos procesos?', 'Órgano frente a metabolismo celular', 'Ambos exclusivamente en el estómago', 'Ambos exclusivamente en el aire', 'Ambos exclusivamente en el corazón'), ('¿Qué proceso produce CO₂ metabólico que luego se exhala?', 'Respiración celular', 'Inspiración', 'Deglución', 'Absorción de agua')]]
BANCO = {}
for i, (nodo, original) in enumerate(PREGUNTAS_DB.items()):
    BANCO[nodo] = [original]
    for j, (texto, correcta, *distractores) in enumerate(VARIANTES[i], 1):
        opciones = distractores[:]
        opciones.insert((i+j)%4, correcta)
        BANCO[nodo].append(dict(id=f"P{i+1}_{j}", enunciado=texto, opciones=[dict(letra=l,texto=t,es_correcta=t==correcta,misconception_id=None if t==correcta else f"{i+1}:{j}:{l}") for l,t in zip("ABCD",opciones)], pistas={1:original['pistas'][1],2:original['pistas'][2],3:original['pistas'][3]}))

# Etiquetas operativas por contenido, no diagnósticos clínicos ni validados.
TEMAS = [
 ['ruta','absorcion','ruta','absorcion','digestion','ruta','ruta','absorcion','ruta','ruta'],
 ['uso','uso','energia','ruta','energia','energia','uso','uso','ruta','uso'],
 ['ruta','origen','ruta','ruta','ventilacion','ventilacion','forma','ruta','ruta','origen'],
 ['coordinacion','bombeo','intercambio','coordinacion','coordinacion','bombeo','intercambio','coordinacion','coordinacion','coordinacion'],
 ['simultaneo','plasma','hemoglobina','hemoglobina','simultaneo','hemoglobina','plasma','simultaneo','flujo','simultaneo'],
 ['diferencia','pulmon','celula','celula','pulmon','celula','diferencia','diferencia','diferencia','celula']]
for i, (n, qs) in enumerate(BANCO.items()):
    for j,q in enumerate(qs):
        q['tema']=TEMAS[i][j]
        correcta=next(o['texto'] for o in q['opciones'] if o['es_correcta'])
        q['pistas']={1: 'Compara las alternativas considerando el tema: '+q['tema']+'.', 3:'Concepto clave: '+correcta+'. Explica por qué las otras alternativas no corresponden.'}

# Rutas independientes: no se desbloquea un requisito no dominado.
_n = tuple(GRAFO_BIOLOGIA)
GRAFO_BIOLOGIA[_n[4]]['dependencias'] = [_n[0]]
GRAFO_BIOLOGIA[_n[5]]['dependencias'] = [_n[1]]
APOYOS = {
'ruta': ('Distingue el lugar de origen, el medio de transporte y el destino.', 'Los órganos intercambian sustancias con los capilares; la circulación conecta tejidos distantes.'),
'absorcion': ('Piensa en la superficie de contacto entre alimento digerido y sangre.', 'Las vellosidades amplían la superficie intestinal disponible para el paso de nutrientes.'),
'digestion': ('Distingue descomponer alimentos de distribuirlos.', 'Las enzimas transforman moléculas grandes en unidades que pueden atravesar el epitelio.'),
'uso': ('Distingue reactivos, productos y lugar del metabolismo.', 'La oxidación de nutrientes permite transferir energía química a moléculas utilizables por la célula.'),
'energia': ('Piensa en el metabolismo dentro de la célula, no en el movimiento de aire.', 'La energía de los nutrientes se transfiere mediante reacciones celulares; el oxígeno participa en las etapas aeróbicas.'),
'origen': ('Distingue dónde se produce un desecho y dónde se elimina.', 'El metabolismo de los tejidos genera desechos que deben transportarse hacia órganos de eliminación.'),
'ventilacion': ('Piensa en el movimiento de aire y el gradiente de gases.', 'Renovar el aire alveolar mantiene el intercambio de gases entre sangre y ambiente.'),
'forma': ('Considera que un gas puede transformarse químicamente en la sangre.', 'El CO₂ reacciona reversiblemente con agua y puede transportarse como ion disuelto.'),
'coordinacion': ('Considera qué ocurre si uno de los dos sistemas funciona mal.', 'Durante el esfuerzo aumentan las demandas celulares; ventilación y perfusión deben coordinarse.'),
'bombeo': ('Distingue la bomba del lugar de intercambio.', 'La contracción muscular de un órgano impulsa sangre por los vasos.'),
'intercambio': ('Piensa en la dirección de cada gas entre aire y sangre.', 'Los gases difunden según diferencias de presión parcial en la superficie alveolar.'),
'simultaneo': ('Distingue los componentes de la sangre y sus funciones.', 'La sangre contiene una fase líquida y células especializadas que cumplen funciones complementarias.'),
'plasma': ('Piensa en la fase líquida de la sangre.', 'Las moléculas solubles pueden viajar disueltas en el componente acuoso sanguíneo.'),
'hemoglobina': ('Busca la relación entre proteína, célula y transporte de gas.', 'Una proteína de los eritrocitos se une reversiblemente al oxígeno.'),
'flujo': ('Considera hacia dónde se mueve la sangre.', 'Los vasos se clasifican según su relación con la salida y retorno de sangre al corazón.'),
'diferencia': ('Distingue intercambio de gases de transformación química de nutrientes.', 'El intercambio con el ambiente y el metabolismo intracelular son procesos complementarios, no idénticos.'),
'pulmon': ('Piensa en las estructuras que contactan aire y capilares.', 'La ventilación renueva el aire y facilita la difusión de gases.'),
'celula': ('Considera qué ocurre dentro de las células incluso en reposo.', 'Las células necesitan energía continuamente y transforman nutrientes mediante rutas metabólicas.')}
for qs in BANCO.values():
    for q in qs:
        pista, refuerzo = APOYOS[q['tema']]
        q['pistas'] = {1:pista, 2:refuerzo+' Imagina qué sucedería si este proceso se interrumpiera.', 3:refuerzo}

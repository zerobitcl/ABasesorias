# -*- coding: utf-8 -*-
"""Genera las landings de familia y penal. El texto vive aquí para no duplicar el esqueleto."""
import html
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://abasesoriaslegales.cl"
LOGO = f"{BASE}/wp-content/uploads/2026/03/logo-512.webp"
MAPS = "https://www.google.com/maps/place/Ar%C3%A9valo+y+Bolados+Abogados+Copiap%C3%B3+-+Copiapo/@-27.3661008,-70.3304619,17z"
SAME_AS = [
    "https://www.instagram.com/ab_asesorias_legales_abogados/",
    "https://www.facebook.com/share/1FXYryxfmD/",
    MAPS,
    "https://www.linkedin.com/in/marcelo-ar%C3%A9valo-inarejo-2aa40a126/",
    "https://www.linkedin.com/in/constanza-bolados-thomas-420290196/",
]
FOTO_MARCELO = f"{BASE}/wp-content/uploads/2026/03/Ab-abogados-foto.webp"
FOTO_CONSTANZA = f"{BASE}/wp-content/uploads/2026/03/ab-abogados-foto2.webp"
REVIEWS = {
    "Familia": [
        ("Ximena Rojas Osorio", "En mi caso llevaron dos causas, civil y familiar, ambas con resultados favorables. Te mantienen informado de cada diligencia."),
        ("Roxana Pacheco", "Valoramos que siempre mantuviera el foco en el bienestar de los niños. El resultado nos deja muy felices como familia."),
    ],
    "Penal": [
        ("María de los Ángeles Moraga", "Pusimos en sus manos el problema judicial de mi hijo y quedó absuelto de toda culpa."),
        ("Patricio Olmos Bustamante", "Lograron la libertad de un familiar en un caso muy complejo, con contención a la familia durante todo el proceso."),
    ],
}

FAM = "abogado-familia-copiapo"
PEN = "abogado-penalista-copiapo"

PAGES = [
    {
        "slug": FAM,
        "area": "Familia",
        "hub": None,
        "matter": "derecho de familia",
        "title": "Abogado de Familia en Copiapó | Arévalo & Bolados",
        "desc": "Abogado de familia en Copiapó para divorcio, alimentos, cuidado personal, visitas, VIF y medidas de protección. Atención en el Juzgado de Familia, Colipí 570.",
        "h1": ("Abogado de familia", "en Copiapó"),
        "tag": "Juzgado de Familia de Copiapó",
        "lead": "Divorcio, pensión de alimentos, cuidado personal, visitas, salida del país y causas VIF se tramitan en el mismo tribunal, con reglas distintas. En Colipí 570 ordenamos su causa antes de la primera audiencia.",
        "situations": [
            ("divorcio-copiapo", "Divorcio", "Mutuo acuerdo, unilateral y compensación económica, con el régimen de los hijos cuando corresponde."),
            ("pension-alimentos-copiapo", "Pensión de alimentos", "Demanda, aumento y rebaja según la necesidad de quien recibe y la capacidad de quien paga."),
            ("cobro-pension-alimentos-copiapo", "Cobro de alimentos", "Cuando ya existe una resolución y el pago no llega: retención, apremio y registro de deudores."),
            ("cese-alimentos-copiapo", "Cese de alimentos", "La obligación no se extingue sola. El cese lo declara el tribunal."),
            ("cuidado-personal-copiapo", "Cuidado personal", "La tuición, exclusiva o compartida, se decide por el interés del niño, niña o adolescente."),
            ("visitas-copiapo", "Visitas", "Relación directa y regular: calendario, vacaciones e incumplimiento."),
            ("medidas-de-proteccion-copiapo", "Medidas de protección", "Resguardo urgente de un niño, niña o adolescente ante una situación de riesgo."),
            ("salida-del-pais-copiapo", "Salida del país", "Autorización judicial cuando el otro padre o madre niega un viaje del hijo."),
            ("causas-vif-copiapo", "Causas VIF", "Violencia intrafamiliar ante el tribunal de familia: medidas de alejamiento y protección."),
        ],
        "process_title": "Cómo entra una causa al Juzgado de Familia de Copiapó",
        "process_lead": "El tribunal de familia no es un juzgado civil ni el de garantía. El ingreso, la audiencia y la prueba tienen otro ritmo.",
        "steps": [
            ("Relato y papeles", "En la reserva separamos qué se puede pedir hoy y qué documento falta: certificados, liquidaciones, chats, resoluciones anteriores."),
            ("Ingreso", "La demanda o la solicitud se presenta ante el Juzgado de Familia de Copiapó, con el tribunal competente según el domicilio del niño o de quien pide protección."),
            ("Audiencia", "El juez cita a las partes. Si hay acuerdo completo y está bien redactado, el tribunal puede aprobarlo. Si no hay acuerdo, fija la prueba."),
            ("Cumplimiento", "Una sentencia que no se cumple abre otra vía: cobro, apremio o una nueva solicitud. No se resuelve por WhatsApp con la otra parte."),
        ],
        "close": "Marcelo Arévalo dirige la estrategia. Constanza Bolados ordena plazos, escritos y la comunicación con usted durante toda la causa.",
        "faqs": [
            ("¿La primera orientación se resuelve por chat?", "No. Por responsabilidad ética no contestamos el fondo del caso por WhatsApp ni por teléfono. La reserva abre una asesoría con costo, y ahí se revisa su materia."),
            ("¿Atienden si vivo en Caldera, Vallenar o Chañaral?", "La oficina está en Copiapó. Según la causa, también se asiste a audiencias en otras comunas de Atacama, o la reunión puede ser por videollamada."),
            ("¿Puedo pedir varias cosas en la misma causa?", "A veces sí: un divorcio con hijos suele tener que regular alimentos, cuidado y visitas. Otras materias, como el cobro o el cese, tienen su propio camino. Eso se define en la asesoría, no en esta página."),
            ("¿Dónde es la reunión?", "Calle Colipí 570, oficina 518, Edificio Valle de Copiapó."),
        ],
    },
    {
        "slug": "divorcio-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "divorcio",
        "title": "Divorcio en Copiapó | Mutuo Acuerdo y Unilateral",
        "desc": "Divorcio en Copiapó de mutuo acuerdo o unilateral, con compensación económica y régimen de los hijos. Tramitación ante el Juzgado de Familia.",
        "h1": ("Divorcio", "en Copiapó"),
        "tag": "Ley de Matrimonio Civil",
        "lead": "El divorcio en Chile exige cese de convivencia: un año si es de mutuo acuerdo y tres si es unilateral. Si hay hijos, el tribunal no cierra la causa sin alimentos, cuidado personal y relación directa.",
        "situations": [
            (None, "Mutuo acuerdo", "Ambos cónyuges firman el acuerdo completo. El cese de convivencia debe llevar al menos un año."),
            (None, "Unilateral", "Uno demanda al otro. El cese de convivencia debe llevar al menos tres años. El demandado puede oponerse y probar."),
            (None, "Compensación económica", "Quien se dedicó al cuidado de los hijos o del hogar puede pedirla dentro del divorcio. No es una multa ni un premio automático."),
            (None, "Hijos en común", "El acuerdo o la sentencia tiene que decir con quién viven, cómo se ven y cuánto se paga de alimentos."),
        ],
        "process_title": "Qué revisamos antes de ingresar el divorcio",
        "process_lead": "Un escrito incompleto se devuelve o se alarga. En Copiapó el Juzgado de Familia mira el acuerdo con el mismo cuidado que la demanda.",
        "steps": [
            ("Cese de convivencia", "Fecha desde la cual viven separados, aunque sigan bajo el mismo techo en piezas distintas. Sin ese hecho no hay divorcio."),
            ("Acuerdo o conflicto", "Si están de acuerdo, el texto tiene que ser claro y equilibrado. Si no, se demanda y se prepara la prueba del cese y de la compensación."),
            ("Hijos", "Cuidado personal, visitas y alimentos se proponen juntos. Un divorcio que los deja en blanco queda cojo."),
            ("Audiencia", "El juez puede aprobar el acuerdo o citar a juicio. No prometemos una fecha: la pauta la pone el tribunal."),
        ],
        "close": "La compensación económica se calcula con la vida real del matrimonio, no con una planilla genérica. Si el conflicto de fondo es solo la pensión o las visitas, a veces conviene una causa distinta. Lo vemos en la reserva.",
        "faqs": [
            ("¿Cuánto hay que llevar separados?", "Un año para el divorcio de mutuo acuerdo y tres años para el unilateral. El plazo se cuenta desde el cese efectivo de la convivencia."),
            ("¿Sirve un acuerdo firmado en la notaría, sin tribunal?", "El divorcio lo declara el juzgado. Un papel privado no disuelve el matrimonio ni fija alimentos exigibles."),
            ("¿La compensación económica es obligatoria?", "No. Hay que pedirla y acreditar el menoscabo económico de quien se dedicó a la familia. La otra parte puede discutir el monto."),
            ("¿Puedo divorciarme si mi cónyuge está en otra ciudad?", "Sí. La causa se tramita en el juzgado de familia competente y la audiencia puede coordinarse según las reglas del tribunal."),
        ],
        "related": ["pension-alimentos-copiapo", "cuidado-personal-copiapo", "visitas-copiapo"],
    },
    {
        "slug": "pension-alimentos-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "pensión de alimentos",
        "title": "Pensión de Alimentos en Copiapó | Demanda y Reajuste",
        "desc": "Demanda, aumento o rebaja de pensión de alimentos en Copiapó. El monto se fija en el Juzgado de Familia según necesidad y capacidad económica.",
        "h1": ("Pensión de alimentos", "en Copiapó"),
        "tag": "Tribunal de Familia",
        "lead": "La pensión no es un porcentaje fijo de internet. El Juzgado de Familia de Copiapó la fija, la sube o la baja según lo que el hijo necesita y lo que el alimentante puede pagar.",
        "situations": [
            (None, "Demanda inicial", "Cuando no hay pensión regulada, o la que se pasa de mano no alcanza y no está en una resolución."),
            (None, "Aumento", "Cuando cambian el colegio, la salud, la edad o los ingresos de quien paga, y el monto quedó corto."),
            (None, "Rebaja", "Cuando quien paga perdió ingresos de verdad. Hay que probarlo. Decir que “está difícil” no basta."),
            (None, "Hasta cuándo", "Los alimentos de un hijo llegan, como regla, hasta los 21 años, y hasta los 28 si estudia una profesión u oficio."),
        ],
        "process_title": "Cómo se construye el monto",
        "process_lead": "El tribunal compara dos columnas. Las armamos con papeles, no con estimaciones.",
        "steps": [
            ("Necesidades", "Colegio, salud, vivienda, transporte y lo ordinario de la edad. En Copiapó y en las comunas mineras el costo de vida no es el de una planilla nacional."),
            ("Capacidad", "Liquidaciones, boletas, arriendos, otros hijos y deudas reales. También se mira el nivel de vida, no solo el sueldo escrito."),
            ("Alimentos provisorios", "Mientras dura el juicio se puede pedir un monto provisorio para que el hijo no quede sin mantención."),
            ("Si no pagan lo ya fijado", "Eso ya no es un aumento: es cobro. Tiene otra vía, con retención, apremio y registro de deudores."),
        ],
        "close": "Si la resolución ya existe y el problema es que no depositan, vaya a cobro de pensión. Si el hijo ya es independiente y se sigue descontando, el camino es el cese.",
        "faqs": [
            ("¿Me pueden fijar un porcentaje del sueldo?", "El tribunal puede regular un monto en dinero o en un porcentaje de los ingresos. Depende de la prueba, no de una cifra única para todos."),
            ("¿Qué llevo a la primera reunión?", "Certificado de nacimiento del hijo, liquidaciones o boletas de ambos si las tiene, gastos escolares y de salud, y cualquier acuerdo o sentencia anterior."),
            ("¿La madre siempre demanda y el padre siempre paga?", "No. Paga quien no tiene el cuidado cotidiano, sea padre o madre, y también puede haber alimentos entre otros parientes en los casos que la ley permite."),
            ("¿Puedo dejar de pagar si no me dejan verlo?", "No. Visitas y alimentos son obligaciones distintas. Incumplir una no autoriza a cortar la otra."),
        ],
        "related": ["cobro-pension-alimentos-copiapo", "cese-alimentos-copiapo", "cuidado-personal-copiapo"],
    },
    {
        "slug": "cobro-pension-alimentos-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "cobro de pensión de alimentos",
        "title": "Cobro de Pensión de Alimentos en Copiapó | Deudores",
        "desc": "Cobro de pensión de alimentos impaga en Copiapó. Retención, apremio y Registro Nacional de Deudores ante el Juzgado de Familia.",
        "h1": ("Cobro de pensión de alimentos", "en Copiapó"),
        "tag": "Deuda ya decretada",
        "lead": "Si ya hay una sentencia, una mediación o una transacción y los meses no se depositan, el paso no es “volver a demandar la pensión”. Es cobrarla, con las herramientas de la ley de abandono y pago de pensiones alimenticias.",
        "situations": [
            (None, "Meses impagos", "Se liquida lo adeudado: cuotas, reajustes e intereses que la resolución permita."),
            (None, "Retención", "El tribunal puede ordenar que el empleador retenga la pensión de la remuneración."),
            (None, "Registro de deudores", "La inscripción en el Registro Nacional de Deudores de Pensiones de Alimentos traba licencia, pasaporte y varios actos patrimoniales."),
            (None, "Apremio", "La ley contempla apremios, y en casos calificados el arresto. No es el primer mensaje de WhatsApp: es una resolución del tribunal."),
        ],
        "process_title": "Qué necesitamos para cobrar en Copiapó",
        "process_lead": "Sin la resolución y sin la cuenta de lo pagado, el tribunal no tiene deuda que liquidar.",
        "steps": [
            ("El título", "Sentencia, acuerdo aprobado o transacción. Si solo hay un pacto de palabra, primero hay que regular la pensión."),
            ("La cuenta", "Meses, montos y lo que sí se pagó. Capturas sueltas no reemplazan una liquidación ordenada."),
            ("Dónde trabaja o cobra", "Empleador, pensión o cuentas, cuando se conocen, para pedir retención."),
            ("Medidas", "Pedimos las que correspondan al atraso y a la conducta del deudor. El arresto no se pide por costumbre."),
        ],
        "close": "Si todavía no existe un monto fijado por el tribunal, el camino es la demanda de alimentos, no el cobro.",
        "faqs": [
            ("¿Con una conversación de WhatsApp puedo cobrar?", "Sirve como antecedente. Para retener sueldo o inscribir en el registro hace falta una pensión decretada por el tribunal o aprobada por él."),
            ("¿El deudor puede ir preso?", "El arresto es un apremio excepcional, no la consecuencia automática del primer mes impago. El tribunal lo evalúa cuando la ley lo permite."),
            ("¿La deuda se borra si el hijo cumple 18?", "La mayoría de edad no perdona lo ya adeudado. El cese hacia el futuro es otra solicitud."),
            ("¿También cobran en Caldera o Vallenar?", "Se cobra ante el tribunal que dictó la pensión o el que sea competente para el cumplimiento. Lo confirmamos con la causa en la mano."),
        ],
        "related": ["pension-alimentos-copiapo", "cese-alimentos-copiapo", "visitas-copiapo"],
    },
    {
        "slug": "cese-alimentos-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "cese de alimentos",
        "title": "Cese de Alimentos en Copiapó | Tribunal de Familia",
        "desc": "Demanda de cese de pensión de alimentos en Copiapó cuando el hijo ya es independiente, cumple 21 o deja de estudiar. No deje de pagar por su cuenta.",
        "h1": ("Cese de alimentos", "en Copiapó"),
        "tag": "La obligación no cae sola",
        "lead": "Cumplir 18, conseguir trabajo o salir de la casa no apaga la pensión. Mientras el tribunal no declare el cese, la cuota sigue corriendo y se puede cobrar.",
        "situations": [
            (None, "Mayoría de edad e independencia", "Si el hijo ya se mantiene solo, se puede pedir el cese. Hay que probar esa independencia."),
            (None, "21 años", "Como regla, los alimentos del hijo llegan hasta los 21. El cese igual conviene dejarlo escrito en una resolución."),
            (None, "28 años y estudios", "Si estudia una profesión u oficio, la obligación puede extenderse hasta los 28. El cese exige acreditar que esa condición ya no existe."),
            (None, "Rebaja, no cese", "Si el hijo sigue dependiendo y solo cambiaron los ingresos, lo que corresponde es una rebaja, no cortar la pensión."),
        ],
        "process_title": "Cómo se pide el cese sin acumular deuda",
        "process_lead": "Dejar de depositar “porque ya es grande” es la forma más rápida de terminar en el registro de deudores.",
        "steps": [
            ("No suspenda el pago", "Hasta que haya resolución, lo no pagado es deuda. La demanda de cese no es permiso para dejar la cuenta en cero."),
            ("Prueba", "Edad, estudios, trabajo, vivienda y gastos del hijo. También la resolución que fijó la pensión."),
            ("Demanda", "Se presenta ante el Juzgado de Familia. La otra parte puede oponerse y sostener que el hijo sigue estudiando o depende."),
            ("Resolución", "Solo desde que el tribunal lo declara cesa la obligación hacia el futuro. Lo anterior se liquida aparte."),
        ],
        "close": "Si el conflicto es el monto y el hijo sigue estudiando, revise aumento o rebaja de alimentos antes de pedir el cese.",
        "faqs": [
            ("¿A los 18 se corta automáticamente?", "No. La regla general de los alimentos del hijo va más allá de la mayoría de edad, y el fin de la obligación lo declara el tribunal."),
            ("¿Y si ya no estudia pero no quiere trabajar?", "Hay que mirar la edad y si todavía tiene derecho. No es un argumento de una línea: se prueba en la causa."),
            ("¿Puedo pedir el cese y la rebaja juntos?", "Se evalúa en la asesoría. Pedir las dos sin fundamento debilita las dos."),
            ("¿Qué pasa con los meses que ya no pagué?", "El cese no los condona. Esa deuda se cobra por la vía de cumplimiento."),
        ],
        "related": ["pension-alimentos-copiapo", "cobro-pension-alimentos-copiapo", FAM],
    },
    {
        "slug": "cuidado-personal-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "cuidado personal",
        "title": "Abogado de Cuidado Personal en Copiapó | Tuición",
        "desc": "Cuidado personal y tuición en Copiapó, exclusivo o compartido. El Juzgado de Familia decide según el interés del niño, niña o adolescente.",
        "h1": ("Cuidado personal", "en Copiapó"),
        "tag": "La tuición, en serio",
        "lead": "“Tuición” es la palabra que la gente busca. En el tribunal se llama cuidado personal: con quién vive el hijo y quién organiza su vida diaria. Puede ser exclusivo o compartido. El criterio es el interés del niño, no quién ganó la pelea.",
        "situations": [
            (None, "Cuidado exclusivo", "El hijo vive con uno de los padres. El otro mantiene la relación directa y, en su caso, los alimentos."),
            (None, "Cuidado compartido", "Ambos sostienen la vida diaria. Solo funciona si la logística en Copiapó —colegio, turnos, distancia— es real."),
            (None, "Cambio de cuidado", "Cuando el régimen vigente ya no protege al hijo: incumplimientos graves, violencia o un cambio de vida que el tribunal pueda evaluar."),
            (None, "No es una propiedad", "Ningún padre o madre “se queda con el hijo” como premio. El juez mira estabilidad, vínculo y cuidado efectivo."),
        ],
        "process_title": "Qué mira el Juzgado de Familia",
        "process_lead": "Informes, declaración del niño cuando corresponde, y la historia de quién ha estado presente. Los chats sirven si muestran hechos, no si son una pelea.",
        "steps": [
            ("Cómo viven hoy", "Con quién duerme, quién lo lleva al colegio, quién va al médico. Eso pesa más que una promesa."),
            ("El otro vínculo", "Pedir el cuidado no borra las visitas. Las proponemos juntas para que el régimen sea cumplible."),
            ("Alimentos", "Quien no tiene el cuidado cotidiano suele quedar obligado a la pensión. Conviene dejarlo regulado en la misma causa."),
            ("Incumplimiento", "Si el régimen no se respeta, se pide cumplimiento. Retener al hijo por cuenta propia empeora la causa."),
        ],
        "close": "Si el problema inmediato es un riesgo para el niño, la vía urgente puede ser una medida de protección, no esperar el juicio de cuidado.",
        "faqs": [
            ("¿La madre tiene preferencia?", "No hay una regla de que la madre gane. El tribunal decide según el interés del hijo y el cuidado que cada uno ha dado."),
            ("¿Desde qué edad lo escuchan?", "Cuando tiene la madurez suficiente, el tribunal puede oírlo. No es un interrogatorio familiar en la casa."),
            ("¿Puedo pedir cuidado compartido si trabajo por turnos en la minería?", "Se puede pedir. Hay que mostrar un calendario real, no uno que el niño no pueda sostener."),
            ("¿Dónde los veo si el cuidado queda con el otro?", "Eso es la relación directa y regular. Conviene fijarla en la misma resolución."),
        ],
        "related": ["visitas-copiapo", "pension-alimentos-copiapo", "medidas-de-proteccion-copiapo"],
    },
    {
        "slug": "visitas-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "visitas y relación directa y regular",
        "title": "Visitas en Copiapó | Relación Directa y Regular",
        "desc": "Relación directa y regular en Copiapó: régimen de visitas, fines de semana, vacaciones e incumplimiento ante el Juzgado de Familia.",
        "h1": ("Visitas", "en Copiapó"),
        "tag": "Relación directa y regular",
        "lead": "La ley no habla de “visitas” como un favor. Habla de relación directa y regular: el hijo tiene derecho a mantener el vínculo con el padre o la madre con quien no vive. El régimen se escribe para cumplirse en Copiapó, no para quedar bonito.",
        "situations": [
            (None, "Régimen ordinario", "Días, horarios, lugar de entrega y quién traslada. Sin eso, cada fin de semana es un conflicto."),
            (None, "Vacaciones y festivos", "Verano, Fiestas Patrias y Navidad se reparten por escrito. La costumbre de un año no obliga al siguiente."),
            (None, "Distancia", "Cuando uno vive en Copiapó y el otro en Caldera, Vallenar u otra ciudad, el calendario tiene que incluir el viaje."),
            (None, "Incumplimiento", "No llegar, llegar tarde o negar la entrega se reclama al tribunal. No se compensa cortando la pensión ni reteniendo al hijo."),
        ],
        "process_title": "Un régimen que el niño pueda vivir",
        "process_lead": "Pedimos lo que se puede cumplir con los turnos, el colegio y la edad. Un régimen imposible se incumple y vuelve al juzgado.",
        "steps": [
            ("Hechos", "Cómo se han visto hasta ahora, qué se ha negado y qué propone cada uno."),
            ("Propuesta", "Un calendario concreto, con vacaciones y con la forma de avisar cambios."),
            ("Cuidado y alimentos", "Las visitas no reemplazan el cuidado personal ni suspenden la pensión."),
            ("Si hay violencia", "El vínculo puede mantenerse con resguardos, o restringirse, si el tribunal ve un riesgo. Esa discusión es distinta de una pelea de horarios."),
        ],
        "close": "Si la negativa a entregar es constante, el cumplimiento se pide en el Juzgado de Familia. Si el riesgo es del niño y no solo del calendario, revise las medidas de protección.",
        "faqs": [
            ("¿Puedo dejar de pagar alimentos si no me lo pasan?", "No. Son deberes distintos. El incumplimiento de las visitas se demanda aparte."),
            ("¿El abuelo puede pedir relación directa?", "En ciertos casos la ley permite que otros parientes pidan un régimen. Se revisa con el vínculo real, no como regla general."),
            ("¿Sirven los chats donde me niegan el fin de semana?", "Sirven si están completos y muestran el hecho. Llévelos ordenados, no un recorte."),
            ("¿Se puede ampliar un régimen que ya existe?", "Sí, con una nueva solicitud, cuando el régimen quedó corto o la edad del hijo cambió las necesidades."),
        ],
        "related": ["cuidado-personal-copiapo", "pension-alimentos-copiapo", "causas-vif-copiapo"],
    },
    {
        "slug": "medidas-de-proteccion-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "medidas de protección",
        "title": "Medidas de Protección en Copiapó | Niños y Adolescentes",
        "desc": "Medidas de protección en Copiapó para niños, niñas y adolescentes en riesgo. Solicitud urgente ante el Juzgado de Familia.",
        "h1": ("Medidas de protección", "en Copiapó"),
        "tag": "Niños, niñas y adolescentes",
        "lead": "Una medida de protección no es un divorcio ni una denuncia penal. Es la vía del Juzgado de Familia cuando un niño, niña o adolescente está en riesgo y hay que resguardar su cuidado, su salud o su colegio ahora.",
        "situations": [
            (None, "Riesgo actual", "Negligencia, abandono, violencia en la casa o una situación que impide al niño estar seguro donde vive."),
            (None, "Cuidado provisorio", "El tribunal puede disponer con quién queda el niño mientras se resuelve el fondo."),
            (None, "Colegio y salud", "También se piden medidas concretas: tratamiento, matrícula, prohibición de actos que lo dañen."),
            (None, "No reemplaza el penal", "Si hay un delito, la fiscalía tiene su causa. La medida de protección corre en familia y puede coexistir."),
        ],
        "process_title": "Qué hacer el día que el riesgo es de hoy",
        "process_lead": "Estas causas se miran con urgencia. Llegar con el relato ordenado ahorra días.",
        "steps": [
            ("Hecho reciente", "Qué pasó, cuándo, quién estaba y si hay lesiones, partes o mensajes."),
            ("Solicitud", "Se ingresa al Juzgado de Familia de Copiapó. El tribunal puede actuar de oficio y pedir informes."),
            ("Medida inmediata", "Puede ser provisoria. No es la tuición definitiva."),
            ("Causa de fondo", "Después se discute cuidado personal, visitas o, si corresponde, la causa VIF o la penal."),
        ],
        "close": "Si usted es el adulto denunciado, también tiene derecho a defenderse con los antecedentes y sin agravar la situación del niño. Lo vemos en reserva, con la resolución en la mano.",
        "faqs": [
            ("¿Es lo mismo que una denuncia en Carabineros?", "No. La denuncia puede abrir una investigación penal. La medida de protección la decreta el juez de familia para proteger al niño."),
            ("¿Me pueden quitar el cuidado ese mismo día?", "El tribunal puede disponer un cuidado provisorio si ve un riesgo. No es automático ni permanente."),
            ("¿Quién puede pedirla?", "Cualquier persona que conozca el riesgo, además de los órganos que la ley señala. El interés que se protege es el del niño."),
            ("¿Atienden estas causas con reserva?", "Sí. Son materias sensibles y la primera reunión es confidencial, con el costo de asesoría que corresponde."),
        ],
        "related": ["causas-vif-copiapo", "cuidado-personal-copiapo", "vif-penal-copiapo"],
    },
    {
        "slug": "salida-del-pais-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "salida del país de un hijo",
        "title": "Autorización de Salida del País de Menores en Copiapó",
        "desc": "Autorización de salida del país para niños y adolescentes en Copiapó cuando el otro padre o madre no firma. Tramitación en el Juzgado de Familia.",
        "h1": ("Autorización de salida del país", "en Copiapó"),
        "tag": "Autorización judicial",
        "lead": "Un niño, niña o adolescente no sale de Chile con la firma de un solo padre o madre si el otro no autoriza. Cuando esa negativa no tiene fundamento, el Juzgado de Familia de Copiapó puede autorizar el viaje.",
        "situations": [
            (None, "Viaje con fecha", "Vacaciones, tratamiento, un familiar. El tribunal quiere fechas, destino, con quién viaja y cuándo vuelve."),
            (None, "Negativa del otro", "Hay que mostrar que se pidió la autorización y que se negó, o que no responde."),
            (None, "No es para no volver", "Si el temor del otro padre es que el niño no regrese, el juez lo va a mirar. Un pasaje de ida sin retorno se cae solo."),
            (None, "Cuidado y visitas", "El viaje no reescribe el cuidado personal. Hay que explicar cómo se retoma el régimen al volver."),
        ],
        "process_title": "Lo que el tribunal pide ver",
        "process_lead": "No autoriza “por si acaso”. Autoriza un viaje concreto, con regreso.",
        "steps": [
            ("Itinerario", "Destino, fechas, quién acompaña, pasajes o reservas, y dónde se alojan."),
            ("Vínculo", "Certificado de nacimiento y la resolución de cuidado o visitas, si existe."),
            ("La negativa", "Mensajes o la constancia de que se pidió la firma y no llegó."),
            ("Regreso", "Cómo y cuándo el hijo vuelve a Copiapó y retoma colegio y régimen."),
        ],
        "close": "Si el conflicto de fondo es que quieren trasladar al hijo a vivir a otro país, eso no es una autorización de vacaciones. Es una discusión de cuidado personal.",
        "faqs": [
            ("¿Basta con el permiso notarizado de un padre?", "Si la ley exige la autorización de ambos, la notaría de uno solo no reemplaza al que falta. Cuando ese padre no firma, la vía es judicial."),
            ("¿Cuánto antes hay que pedirlo?", "Con el tiempo de pauta del Juzgado de Familia. Un pasaje para la próxima semana puede llegar tarde. Traiga las fechas a la reserva."),
            ("¿Pueden negar el viaje?", "Sí. Si el juez estima que hay riesgo de no retorno o que el viaje perjudica al hijo, puede rechazarlo."),
            ("¿Sirve para un adolescente que viaja solo?", "Depende de la edad y de quién autoriza. Lo vemos con los documentos del viaje, no en abstracto."),
        ],
        "related": ["cuidado-personal-copiapo", "visitas-copiapo", FAM],
    },
    {
        "slug": "causas-vif-copiapo",
        "area": "Familia",
        "hub": FAM,
        "matter": "causas VIF en familia",
        "title": "Abogado Causas VIF en Copiapó | Tribunal de Familia",
        "desc": "Violencia intrafamiliar en Copiapó ante el Juzgado de Familia. Medidas de alejamiento, abandono del hogar y protección. Distinta de la causa penal.",
        "h1": ("Causas VIF", "en Copiapó"),
        "tag": "Ley de Violencia Intrafamiliar",
        "lead": "La violencia intrafamiliar tiene dos puertas. Esta es la del Juzgado de Familia: medidas para que cese el maltrato, se regule la casa y se proteja a quien está en riesgo. Si hay lesiones, amenazas o maltrato habitual, además existe una causa penal.",
        "situations": [
            (None, "Medidas de protección del adulto", "Prohibición de acercamiento, abandono del hogar común y otras medidas que el tribunal puede decretar con urgencia."),
            (None, "Hijos en medio", "Cuando el maltrato toca a un niño, se cruza con medidas de protección y con el régimen de cuidado y visitas."),
            (None, "Denuncia y demanda", "La denuncia deja constancia. La solicitud al tribunal de familia pide medidas concretas. No son el mismo escrito."),
            (None, "Quien es denunciado", "También se defiende aquí: plazo, hechos y prueba. Incumplir una medida vigente agrava todo."),
        ],
        "process_title": "Familia y penal no se pisan: se complementan",
        "process_lead": "Una medida de alejamiento del juzgado de familia no es una condena penal. Una formalización en garantía no regula, por sí sola, la pensión.",
        "steps": [
            ("Riesgo de hoy", "Si hay peligro actual, la prioridad es la medida, no el relato perfecto."),
            ("Hechos", "Fechas, partes médicos, mensajes y testigos. Sin adornos."),
            ("Tribunal de familia", "Pedimos lo necesario para separar, proteger y ordenar hijos y casa."),
            ("Si hay delito", "Lesiones, amenazas o maltrato habitual se ven con la fiscalía y el Juzgado de Garantía. Esa es la página de VIF penal."),
        ],
        "close": "No aconsejamos “arreglarlo en la casa” cuando ya hay una medida vigente. Incumplirla es un hecho nuevo.",
        "faqs": [
            ("¿Una discusión es VIF?", "No toda discusión lo es. La ley mira maltrato, en un contexto familiar o de pareja, con la gravedad y la reiteración que corresponde. Eso se califica con los hechos."),
            ("¿Me pueden sacar de la casa el mismo día?", "El tribunal puede decretar el abandono del hogar como medida. No es automática: depende del riesgo que tenga a la vista."),
            ("¿La medida dura para siempre?", "No. Tiene vigencia y se puede revisar. Mientras está vigente, se cumple."),
            ("¿Esto reemplaza la denuncia en fiscalía?", "No. Si el hecho es delito, la causa penal sigue su camino. Aquí se protege y se ordena la vida familiar."),
        ],
        "related": ["vif-penal-copiapo", "medidas-de-proteccion-copiapo", "cuidado-personal-copiapo"],
    },
    {
        "slug": PEN,
        "area": "Penal",
        "hub": None,
        "matter": "defensa penal",
        "title": "Abogado Penalista en Copiapó | Arévalo & Bolados",
        "desc": "Abogado penalista en Copiapó. Defensa desde el control de detención y la formalización hasta el juicio oral. Garantía, TOP y Corte de Apelaciones.",
        "h1": ("Abogado penalista", "en Copiapó"),
        "tag": "Garantía, juicio oral y Corte",
        "lead": "Una causa penal en Copiapó pasa por el Juzgado de Garantía, puede llegar al Tribunal de Juicio Oral en lo Penal y se revisa en la Corte de Apelaciones. Actuamos desde el control de detención. También representamos a víctimas cuando el caso lo permite.",
        "situations": [
            ("delitos-sexuales-copiapo", "Delitos sexuales", "Defensa del imputado y acompañamiento de la víctima, con reserva y sin espectáculo."),
            ("manejo-ebriedad-copiapo", "Ebriedad y Ley Emilia", "Influencia, estado de ebriedad y el agravamiento cuando hay lesiones graves o muerte."),
            ("vif-penal-copiapo", "VIF penal", "Maltrato habitual, lesiones y amenazas en contexto intrafamiliar, ante la fiscalía."),
            ("trafico-drogas-copiapo", "Tráfico", "Ley 20.000: la calificación de tráfico o microtráfico se discute con la prueba, no con una tabla de internet."),
            ("estafas-copiapo", "Estafas", "Querella de la víctima o defensa de quien está imputado. No toda deuda impaga es estafa."),
            (None, "Control de detención", "La primera audiencia, cuando la persona está detenida. Ahí se discute la detención y, si formalizan, las cautelares."),
        ],
        "process_title": "El camino de una causa penal en Copiapó",
        "process_lead": "La fiscalía investiga. El juez de garantía controla. El juicio oral, si se llega, es otro tribunal. No son la misma audiencia.",
        "steps": [
            ("Detención o citación", "Si hay detención, el control es inmediato. Si es citación, igual hay que llegar con la causa leída, no a improvisar."),
            ("Formalización", "La fiscalía dice de qué se le acusa y pide medidas cautelares. Ahí se discute firma, arraigo, domicilio o prisión preventiva, según el caso."),
            ("Investigación", "Plazo, diligencias y prueba. Lo que no se pidió a tiempo no aparece el día del juicio."),
            ("Salida o juicio", "Acuerdo, procedimiento abreviado, simplificado o juicio oral en el TOP de Copiapó. Cada salida tiene costo y conviene decirlo antes de firmar."),
        ],
        "close": "No prometemos libertad ni sobreseimiento. En la reserva decimos el escenario real de esa causa, con el parte y la formalización sobre la mesa.",
        "faqs": [
            ("¿Alcanzan a ir al control de detención?", "Si nos contactan con el nombre, el RUT y la comisaría o el tribunal, vemos si es materialmente posible. El reloj lo pone el juzgado, no nosotros."),
            ("¿Defienden y también representan víctimas?", "Sí, en causas distintas. Nunca a los dos lados del mismo caso."),
            ("¿La primera llamada resuelve si conviene declarar?", "No. Declarar o no se decide con el abogado, en reserva, no por teléfono."),
            ("¿Atienden la Corte de Apelaciones de Copiapó?", "Sí. Apelaciones de cautelares, de juicio y recursos que correspondan se ven en esa Corte."),
        ],
    },
    {
        "slug": "delitos-sexuales-copiapo",
        "area": "Penal",
        "hub": PEN,
        "matter": "delitos sexuales",
        "title": "Abogado Delitos Sexuales en Copiapó | Defensa Penal",
        "desc": "Defensa penal por delitos sexuales en Copiapó y representación de víctimas. Reserva, formalización y juicio ante Garantía y el TOP.",
        "h1": ("Delitos sexuales", "en Copiapó"),
        "tag": "Reserva y prueba",
        "lead": "Estas causas se tramitan con reserva. No las tratamos como un titular. Defendemos a la persona imputada desde la formalización, y también acompañamos a la víctima cuando el estudio puede tomar ese lugar, nunca en el mismo caso.",
        "situations": [
            (None, "Imputado", "Formalización, medidas cautelares y la prueba de la fiscalía. La presunción de inocencia se hace valer en audiencias, no en redes."),
            (None, "Víctima", "Querella, acompañamiento a audiencias reservadas y cuidado para no repetir el relato sin necesidad."),
            (None, "Menores", "Si hay un niño, niña o adolescente, el tribunal aplica reglas especiales de protección. No pedimos detalles por teléfono."),
            (None, "Prueba", "Peritajes, mensajes, declaraciones y plazos. Lo que se contamina al inicio es muy difícil de arreglar después."),
        ],
        "process_title": "Cómo trabajamos esta causa",
        "process_lead": "La primera reunión es confidencial. No se adelanta estrategia por WhatsApp.",
        "steps": [
            ("Silencio útil", "No declarar en comisaría “para explicar” sin abogado. Esa decisión se toma en la asesoría."),
            ("La carpeta", "Queremos el parte, la formalización y lo que la fiscalía ya dijo. Sin eso no hay opinión seria."),
            ("Cautelares", "Prisión preventiva u otras medidas se discuten con los requisitos legales, no con la gravedad del titular."),
            ("Juicio", "Si la causa sigue, se prepara la prueba para el Tribunal de Juicio Oral en lo Penal de Copiapó o la salida que corresponda."),
        ],
        "close": "Si el hecho también afecta el cuidado de un niño, la causa de familia puede correr en paralelo. Son tribunales distintos.",
        "faqs": [
            ("¿Puedo contar el caso por WhatsApp?", "No enviamos ni recibimos el relato íntimo por chat. Se agenda una reunión reservada."),
            ("¿Toman la defensa y la querella a la vez?", "No en la misma causa. Hay un solo lugar posible, y se define antes de aceptar."),
            ("¿La audiencia es pública?", "En materia sexual muchas audiencias son reservadas. Igual hay que prepararse como para un juicio."),
            ("¿Atienden fuera de Copiapó?", "La base está en Copiapó. Según el tribunal de la causa, se ve la asistencia en otras comunas de Atacama."),
        ],
        "related": ["vif-penal-copiapo", "medidas-de-proteccion-copiapo", PEN],
    },
    {
        "slug": "manejo-ebriedad-copiapo",
        "area": "Penal",
        "hub": PEN,
        "matter": "manejo en estado de ebriedad",
        "title": "Abogado Manejo en Estado de Ebriedad en Copiapó | Ley Emilia",
        "desc": "Defensa por conducción en estado de ebriedad o bajo la influencia en Copiapó, y por Ley Emilia cuando hay lesiones graves o muerte.",
        "h1": ("Manejo en ebriedad", "en Copiapó"),
        "tag": "Ley de Tránsito y Ley Emilia",
        "lead": "No es lo mismo conducir bajo la influencia del alcohol que en estado de ebriedad, ni es lo mismo un control en la noche que un resultado de lesiones graves o muerte. La Ley Emilia cambia el peso de la causa cuando ese resultado existe.",
        "situations": [
            (None, "Bajo la influencia", "Desde 0,3 y bajo 0,8 gramos de alcohol por litro de sangre. Tiene pena y consecuencia en la licencia, menor que la ebriedad."),
            (None, "Estado de ebriedad", "Desde 0,8 gramos por litro. La fiscalía formaliza y el juez discute cautelares y la licencia."),
            (None, "Alcotest y contramuestra", "El resultado, la cadena y el derecho a la contramuestra se revisan con el parte. No se “anulan” por pedirlos con fuerza."),
            (None, "Ley Emilia", "Si hay lesiones graves, gravísimas o muerte, o la huida del lugar en los casos que la ley sanciona, la causa deja de ser un parte de tránsito común."),
        ],
        "process_title": "De la comisaría al Juzgado de Garantía",
        "process_lead": "Muchas de estas causas empiezan detenidas. El control de detención es la primera audiencia, no la última.",
        "steps": [
            ("Parte y grados", "Hora, lugar en Copiapó o en la ruta, resultado del examen y si hubo choque o lesionados."),
            ("Control de detención", "Se revisa si la detención se ajustó a la ley y qué pide la fiscalía."),
            ("Licencia", "La suspensión o la inhabilitación para conducir es parte del caso, no un trámite aparte que se ignore."),
            ("Salida", "Simplificado, abreviado o juicio. Cada uno se explica con la pena posible antes de aceptar."),
        ],
        "close": "Si hubo lesionados graves o un fallecido, dígalo al reservar. No es la misma audiencia que un control sin resultado.",
        "faqs": [
            ("¿Con 0,5 gramos es ebriedad?", "No. Desde 0,3 y bajo 0,8 es conducción bajo la influencia. Desde 0,8 es estado de ebriedad. Las penas no son iguales."),
            ("¿Me pueden dejar sin licencia?", "Sí. La ley de tránsito contempla suspensión e inhabilitación según el caso y la reincidencia. El plazo exacto sale de la causa, no de una tabla publicada aquí."),
            ("¿Conviene declararme culpable en el parte?", "No firme ni declare estrategia en la comisaría. Eso se decide con el abogado."),
            ("¿La Ley Emilia se aplica a todo control?", "No. Se aplica cuando el resultado o la conducta que la ley describe está presente. Un control sin lesionados no es, por eso solo, Ley Emilia."),
        ],
        "related": [PEN, "vif-penal-copiapo", "estafas-copiapo"],
    },
    {
        "slug": "vif-penal-copiapo",
        "area": "Penal",
        "hub": PEN,
        "matter": "VIF penal",
        "title": "Abogado VIF Penal en Copiapó | Maltrato Habitual",
        "desc": "Defensa y querella por violencia intrafamiliar penal en Copiapó: maltrato habitual, lesiones y amenazas ante la Fiscalía y el Juzgado de Garantía.",
        "h1": ("VIF penal", "en Copiapó"),
        "tag": "Fiscalía y Juzgado de Garantía",
        "lead": "Cuando la violencia intrafamiliar es delito —lesiones, amenazas, maltrato habitual— la causa la lleva la fiscalía ante el Juzgado de Garantía de Copiapó. Las medidas del tribunal de familia pueden existir al mismo tiempo, y no se reemplazan.",
        "situations": [
            (None, "Maltrato habitual", "No es un solo episodio. La ley pide una trayectoria de maltrato en el contexto familiar o de pareja."),
            (None, "Lesiones y amenazas", "El parte médico y el contexto importan. La calificación la discute la fiscalía y la defensa."),
            (None, "Víctima", "Querella, cautelares de alejamiento y coordinación con lo que ya decretó el juzgado de familia."),
            (None, "Imputado", "Formalización, prohibición de acercamiento, arresto domiciliario o prisión preventiva, solo si se cumplen los requisitos."),
        ],
        "process_title": "Dos causas, una familia",
        "process_lead": "Es fácil perder una audiencia porque se creyó que “la de familia cubría la penal”. No la cubre.",
        "steps": [
            ("Qué tribunal citó", "Familia, garantía o los dos. Pedimos las resoluciones de ambos."),
            ("Medidas vigentes", "Acercarse al hogar o escribir “para conversar” puede ser un incumplimiento y un hecho nuevo."),
            ("Prueba", "Partes, mensajes completos, testigos. No un resumen editado."),
            ("Salida penal", "La pena posible y la cautelar se explican antes de cualquier acuerdo. En paralelo se ordena hijos, casa y alimentos en familia."),
        ],
        "close": "Si todavía no hay fiscalía y lo urgente es la casa y los hijos, empiece por las causas VIF de familia. Si ya lo citó garantía, esta es la vía.",
        "faqs": [
            ("¿Una medida de alejamiento de familia es una condena?", "No. Es una medida de protección. La condena penal, si llega, la dicta el juez penal después del procedimiento."),
            ("¿Puedo acercarme si el otro me escribe?", "Si hay una prohibición vigente, no. El mensaje del otro no la levanta. La levanta el tribunal."),
            ("¿Toman la defensa de la persona formalizada?", "Sí. También la querella de la víctima, nunca las dos en el mismo caso."),
            ("¿Qué llevo a la reserva?", "La citación, la formalización si ya existe, la medida de familia y el parte médico. Con eso se puede hablar en concreto."),
        ],
        "related": ["causas-vif-copiapo", "medidas-de-proteccion-copiapo", PEN],
    },
    {
        "slug": "trafico-drogas-copiapo",
        "area": "Penal",
        "hub": PEN,
        "matter": "tráfico de drogas",
        "title": "Abogado Tráfico de Drogas en Copiapó | Ley 20.000",
        "desc": "Defensa por tráfico y microtráfico en Copiapó. Ley 20.000 ante el Juzgado de Garantía y el Tribunal de Juicio Oral en lo Penal.",
        "h1": ("Tráfico de drogas", "en Copiapó"),
        "tag": "Ley 20.000",
        "lead": "La fiscalía no cierra la causa con el peso de lo incautado. Califica tráfico, microtráfico u otra figura según la cantidad, la forma de tenencia y el contexto. Esa calificación se discute con la carpeta, no con una tabla publicada en internet.",
        "situations": [
            (None, "Flagrancia", "Control en la calle, en un vehículo o en un domicilio en Copiapó. El control de detención suele ser la primera audiencia."),
            (None, "La calificación", "Tráfico y microtráfico no tienen la misma pena ni la misma cautelar. El defensa revisa cómo la fiscalía armó esa palabra."),
            (None, "La prueba", "Cadena de custodia, acta, testigos y lo que se atribuye a cada persona cuando hay varios detenidos."),
            (None, "Cautelares", "Prisión preventiva no es automática. Se discute peligro para la sociedad, para la investigación y la pena posible."),
        ],
        "process_title": "Lo que no se hace en estas causas",
        "process_lead": "No orientamos sobre cantidades ni sobre cómo portar. Orientamos la defensa de quien ya está imputado.",
        "steps": [
            ("Identificar la audiencia", "Control de detención, formalización o juicio. Cada una tiene una tarea distinta."),
            ("Leer el parte", "Hora, lugar, quién encontró qué y qué dijo cada uno. Una frase en el parte pesa."),
            ("Discutir la figura", "Si la fiscalía dijo tráfico y los hechos muestran otra cosa, se dice en el tribunal, con prueba."),
            ("No declarar a ciegas", "La decisión de declarar se toma con el abogado, antes, no en el pasillo."),
        ],
        "close": "Si la citación es de hoy o hay alguien detenido, dígalo al inicio del mensaje de reserva, con el nombre y el tribunal.",
        "faqs": [
            ("¿Publican aquí cuántos gramos son microtráfico?", "No. Esos márgenes no ayudan a la defensa y no reemplazan la carpeta. La figura se discute en la causa."),
            ("¿El consumo es delito?", "El consumo personal está tratado de una forma distinta al tráfico. Si hay formalización, lo que importa es el hecho que la fiscalía imputa, no la etiqueta que usó un amigo."),
            ("¿Pueden ir al control de detención el mismo día?", "Si el aviso llega a tiempo y hay cupo de audiencia, se intenta. No se garantiza sin conocer la hora del tribunal."),
            ("¿La prisión preventiva dura toda la investigación?", "Tiene que revisarse. No es una pena anticipada, aunque en los hechos pese como si lo fuera."),
        ],
        "related": [PEN, "manejo-ebriedad-copiapo", "delitos-sexuales-copiapo"],
    },
    {
        "slug": "estafas-copiapo",
        "area": "Penal",
        "hub": PEN,
        "matter": "estafas",
        "title": "Abogado de Estafas en Copiapó | Querella y Defensa",
        "desc": "Estafas en Copiapó: querella para la víctima y defensa del imputado. Transferencias, compraventas y la diferencia con una deuda civil.",
        "h1": ("Estafas", "en Copiapó"),
        "tag": "Víctima o imputado",
        "lead": "No todo pago que no llegó es estafa. La estafa exige engaño y ánimo de defraudar. Si usted transfirió y desaparecieron, o si lo formalizaron por una venta que salió mal, el camino penal y el camino civil no son el mismo.",
        "situations": [
            (None, "Víctima", "Transferencia, seña de un vehículo, arriendo o encargo. Hay que guardar comprobantes, chats completos y datos de la cuenta."),
            (None, "Querella", "La denuncia abre la investigación. La querella le da a la víctima un lugar propio en la causa, cuando conviene interponerla."),
            (None, "Imputado", "Una deuda civil impaga no se convierte en delito por enojo del acreedor. La defensa separa el incumplimiento del engaño."),
            (None, "Prueba que se pierde", "Borrar el chat, devolver “en efectivo sin papel” o seguir negociando sin dejar constancia debilita los dos lados."),
        ],
        "process_title": "Antes de elegir penal o civil",
        "process_lead": "En Copiapó vemos ambas. Meter una deuda al juzgado de garantía, cuando no hay engaño, hace perder tiempo. Dejar una estafa solo en un juicio civil puede dejar el dinero más lejos.",
        "steps": [
            ("Los papeles", "Transferencias, contratos, publicaciones y la conversación completa, no el último mensaje."),
            ("El relato del engaño", "Qué le hicieron creer, en qué momento, y qué habría hecho si lo hubiera sabido."),
            ("Denuncia y querella", "Dónde está la causa, qué dijo la fiscalía y si todavía se puede pedir diligencias."),
            ("Defensa", "Si ya hay citación o formalización, no se explica el negocio en la fiscalía sin haberlo revisado antes."),
        ],
        "close": "El estudio también tramita juicios civiles de cobranza. Si al revisar el caso el problema es solo una deuda, se dice con claridad y se cambia de vía.",
        "faqs": [
            ("¿Me devolvieron con una promesa. ¿Es estafa?", "Puede serlo, si desde el inicio hubo engaño. También puede ser un incumplimiento civil. La diferencia está en los hechos, y se ve en la reserva."),
            ("¿Sirve la captura de la transferencia?", "Sí, junto con el destino, la fecha y el chat. Sola no cuenta la historia."),
            ("¿Puedo querellarme y además demandar la plata?", "A veces las dos vías conviven. No siempre conviene presentarlas el mismo día. Lo ordenamos según el estado de la causa."),
            ("¿Y si el dinero salió a una cuenta de otra región?", "La investigación puede salir de Copiapó. Igual se puede empezar aquí si el engaño ocurrió en esta ciudad o si usted vive acá, según las reglas de competencia."),
        ],
        "related": [PEN, "manejo-ebriedad-copiapo", "trafico-drogas-copiapo"],
    },
]

# related default for hubs: first children
for p in PAGES:
    if "related" not in p:
        p["related"] = [s[0] for s in p["situations"] if s[0]][:3]


def e(text):
    return html.escape(text, quote=True)


def find(slug):
    for p in PAGES:
        if p["slug"] == slug:
            return p
    raise KeyError(slug)


def crumbs(p):
    items = [("Inicio", "/")]
    if p["area"] == "Familia":
        items.append(("Familia", f"/{FAM}/"))
    else:
        items.append(("Penal", f"/{PEN}/"))
    if p["hub"]:
        items.append((p["h1"][0], None))
    else:
        items[-1] = (p["area"], None)
    return items


def schema(p):
    url = f"{BASE}/{p['slug']}/"
    crumbs_ld = []
    pos = 1
    for name, href in crumbs(p):
        entry = {"@type": "ListItem", "position": pos, "name": name}
        if href:
            entry["item"] = BASE + href if href.startswith("/") else href
        else:
            entry["item"] = url
        crumbs_ld.append(entry)
        pos += 1
    graph = [
        {
            "@type": "BreadcrumbList",
            "itemListElement": crumbs_ld,
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in p["faqs"]
            ],
        },
        {
            "@type": "Service",
            "name": p["title"].split("|")[0].strip(),
            "serviceType": p["matter"],
            "url": url,
            "areaServed": {"@type": "City", "name": "Copiapó"},
            "provider": {
                "@type": "LegalService",
                "@id": BASE + "/#legalservice",
                "name": "Arévalo & Bolados",
                "url": BASE + "/",
                "telephone": "+56950353026",
                "hasMap": MAPS,
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "Calle Colipí N°570, Oficina 518, Edificio Valle de Copiapó",
                    "addressLocality": "Copiapó",
                    "addressRegion": "Atacama",
                    "postalCode": "1530450",
                    "addressCountry": "CL",
                },
                "geo": {
                    "@type": "GeoCoordinates",
                    "latitude": -27.3661008,
                    "longitude": -70.3304619,
                },
                "sameAs": SAME_AS,
            },
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def render(p):
    url = f"{BASE}/{p['slug']}/"
    crumb_html = []
    for name, href in crumbs(p):
        if href:
            crumb_html.append(f'<a href="{e(href)}">{e(name)}</a>')
        else:
            crumb_html.append(f"<span>{e(name)}</span>")
    situations = []
    for item in p["situations"]:
        href, title, text = item
        if href:
            body = f'<h3><a href="/{e(href)}/">{e(title)} en Copiapó</a></h3><p>{e(text)}</p>'
        else:
            body = f"<h3>{e(title)}</h3><p>{e(text)}</p>"
        situations.append(f"<article class=\"card\">{body}</article>")
    steps = "".join(
        f"<article class=\"step\"><h3>{e(t)}</h3><p>{e(d)}</p></article>" for t, d in p["steps"]
    )
    faqs = "".join(
        f"<details class=\"faq-item\"><summary>{e(q)}</summary><p>{e(a)}</p></details>"
        for q, a in p["faqs"]
    )
    related = []
    for slug in p.get("related", []):
        r = find(slug)
        related.append(
            f'<a href="/{e(slug)}/"><span>{e(r["area"])}</span><h3>{e(r["h1"][0])} {e(r["h1"][1])}</h3></a>'
        )
    quotes = "".join(
        f'<blockquote class="quote"><p>{e(text)}</p><footer>{e(name)}, reseña en Google</footer></blockquote>'
        for name, text in REVIEWS[p["area"]]
    )
    return f"""<!doctype html>
<html lang="es-CL">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#070B12">
  <title>{e(p["title"])}</title>
  <meta name="description" content="{e(p["desc"])}">
  <meta name="robots" content="index,follow">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{LOGO}" type="image/webp" sizes="512x512">
  <link rel="apple-touch-icon" href="{LOGO}" sizes="512x512">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_CL">
  <meta property="og:site_name" content="Arévalo &amp; Bolados">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(p["title"])}">
  <meta property="og:description" content="{e(p["desc"])}">
  <meta property="og:image" content="{LOGO}">
  <meta property="og:image:alt" content="Logotipo Arévalo &amp; Bolados – Estudio Jurídico en Copiapó">
  <meta property="og:image:width" content="512">
  <meta property="og:image:height" content="512">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{e(p["title"])}">
  <meta name="twitter:description" content="{e(p["desc"])}">
  <meta name="twitter:image" content="{LOGO}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Playfair+Display:ital,wght@0,600;1,600&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/landing.css?v=3">
  <script type="application/ld+json">{schema(p)}</script>
</head>
<body data-matter="{e(p["matter"])}">
  <header class="header">
    <div class="container header__inner">
      <a class="brand-wrap" href="/">
        <img class="brand-logo" src="{LOGO}" alt="Logotipo de Arévalo y Bolados, abogados en Copiapó" width="512" height="512">
        <span class="brand-text"><span class="brand-title">Arévalo &amp; Bolados</span><span class="brand-subtitle">Estudio jurídico Copiapó</span></span>
      </a>
      <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-menu" aria-label="Abrir menú"><span></span><span></span><span></span></button>
      <nav class="nav" id="nav-menu">
        <a class="nav-link" href="/">Inicio</a>
        <a class="nav-link" href="/{FAM}/">Familia</a>
        <a class="nav-link" href="/{PEN}/">Penal</a>
        <a class="nav-link" href="#reserva">Reservar</a>
      </nav>
    </div>
  </header>
  <main>
  <section class="hero">
    <div class="container">
      <nav class="crumb" aria-label="Ruta">{' / '.join(crumb_html)}</nav>
      <p class="hero-tag">{e(p["tag"])}</p>
      <h1>{e(p["h1"][0])} <span>{e(p["h1"][1])}</span></h1>
      <p class="hero-desc">{e(p["lead"])}</p>
      <div class="hero-actions"><a class="btn btn-primary" href="#reserva">Reservar asesoría</a></div>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <h2>{'Materias de ' + e(p["area"].lower()) if not p["hub"] else 'Cuándo corresponde esta vía'}</h2>
      <p class="lede">{'Cada enlace es una causa distinta. Entre a la que se parece a la suya.' if not p["hub"] else 'Estas son las situaciones en las que esta página sirve. Si la suya es otra, las materias relacionadas están al final.'}</p>
      <div class="card-grid">{''.join(situations)}</div>
    </div>
  </section>
  <section class="section section-white">
    <div class="container">
      <h2>{e(p["process_title"])}</h2>
      <p class="lede">{e(p["process_lead"])}</p>
      <div class="step-grid">{steps}</div>
      <p class="note">{e(p["close"])}</p>
    </div>
  </section>
  <section class="section" id="faq">
    <div class="container">
      <h2>Preguntas frecuentes</h2>
      <div class="faq-list">{faqs}</div>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <h2>Materias relacionadas</h2>
      <div class="related-grid related">{''.join(related)}</div>
    </div>
  </section>
  <section class="section section-white" id="equipo">
    <div class="container">
      <h2>Quién lleva la causa</h2>
      <div class="authors">
        <article class="author">
          <img src="{FOTO_MARCELO}" alt="Marcelo Arévalo Inarejo, abogado litigante en Copiapó" width="647" height="971" loading="lazy">
          <div>
            <h3>Marcelo Arévalo Inarejo</h3>
            <p>Abogado y socio fundador. Dirige la estrategia y litiga en los tribunales de Copiapó y en la Corte de Apelaciones.</p>
            <a href="https://www.linkedin.com/in/marcelo-ar%C3%A9valo-inarejo-2aa40a126/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
          </div>
        </article>
        <article class="author">
          <img src="{FOTO_CONSTANZA}" alt="Constanza Bolados Thomas, gestión de causas en Copiapó" width="647" height="971" loading="lazy">
          <div>
            <h3>Constanza Bolados Thomas</h3>
            <p>Socia fundadora. Ordena plazos, escritos y la comunicación con el cliente durante toda la causa.</p>
            <a href="https://www.linkedin.com/in/constanza-bolados-thomas-420290196/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
          </div>
        </article>
      </div>
    </div>
  </section>
  <section class="section" id="resenas">
    <div class="container">
      <h2>5.0 en Google, 106 reseñas</h2>
      <p class="lede">Calificación pública de la ficha de Google del estudio en Copiapó. No es un promedio armado en esta página.</p>
      <div class="quotes">{quotes}</div>
      <p class="note"><a href="{MAPS}" target="_blank" rel="noopener noreferrer">Ver las 106 reseñas en Google</a></p>
    </div>
  </section>
  <section class="section reserva" id="reserva">
    <div class="container reserva-box">
      <div class="reserva-content">
        <h2>Reservar asesoría</h2>
        <p>La primera reunión es pagada. Por responsabilidad ética no resolvemos el fondo del caso por chat ni por teléfono. El costo depende de la materia.</p>
        <div class="checkbox-field">
          <input id="accept-terms" type="checkbox">
          <label for="accept-terms">Entiendo que no se resuelven dudas por chat ni por llamada, y que la asesoría legal tiene un costo asociado.</label>
        </div>
        <a id="btn-wa-reserva" class="btn btn-wa js-wa is-disabled" href="#" aria-disabled="true" tabindex="-1">Reservar por WhatsApp</a>
      </div>
      <div>
        <article class="r-step"><h3>1. Diga la materia</h3><p>El mensaje ya nombra {e(p["matter"])}. Agregue si hay audiencia o detención y la fecha.</p></article>
        <article class="r-step"><h3>2. Coordinamos el pago</h3><p>Sin ese paso no hay reunión. Así el tiempo de la audiencia queda preparado.</p></article>
        <article class="r-step"><h3>3. Nos vemos en Colipí 570</h3><p>Oficina 518, Edificio Valle de Copiapó, o por videollamada si vive fuera de la ciudad.</p></article>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <div class="contact-strip">
        <strong>Arévalo &amp; Bolados</strong>
        <p>Calle Colipí N°570, oficina 518, Edificio Valle de Copiapó.</p>
        <p><a class="js-wa" href="#">+56 9 5035 3026</a> · <a href="mailto:contacto@abasesoriaslegales.cl">contacto@abasesoriaslegales.cl</a></p>
        <p><a href="{MAPS}" target="_blank" rel="noopener noreferrer">Ver reseñas y ubicación en Google</a></p>
      </div>
    </div>
  </section>
  </main>
  <footer class="footer">
    <div class="container">
      <nav aria-label="Pie">
        <a href="/">Inicio</a>
        <a href="/{FAM}/">Abogado de familia</a>
        <a href="/{PEN}/">Abogado penalista</a>
      </nav>
      <p>Esta página describe el servicio del estudio. No reemplaza una asesoría.</p>
      <p>© <span id="year"></span> Arévalo &amp; Bolados. Copiapó, Región de Atacama.</p>
    </div>
  </footer>
  <script src="/js/landing.js" defer></script>
</body>
</html>
"""


def main():
    for p in PAGES:
        folder = ROOT / p["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(render(p), encoding="utf-8")
        print(p["slug"])


if __name__ == "__main__":
    main()

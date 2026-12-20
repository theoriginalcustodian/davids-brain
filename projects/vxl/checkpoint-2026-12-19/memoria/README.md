# Memoria de la sesión local

Copia del 2026-12-19. Son decisiones y criterios de David que no están en el código. En la nube no existe esa memoria: **lo nuevo se anota en theoriginalcustodian/vxl-lighting#200** y la PC lo copia después.

Quedaron afuera las notas que solo sirven en la PC: consolas, MCP, grabación del 3D y la notebook de shows. Las menciones a «esta sesión» y las rutas de Windows son de la sesión local.

## Leer antes de empezar el sprint

- [Plataforma de clientes](project_plataforma_clientes.md) — 2026-12-18: agentes automatizan onboarding+diseño; «Asistente con IA» declarado; chat web+email (WhatsApp #146); plataforma con usuarios y carpeta de entregas; reemplaza Google Forms/Drive; MVP en issue #165 (M0 = ADR plataforma + prueba guía #164)
- [Arquitectura de la plataforma](project_arquitectura_plataforma_temporal.md) — 2026-12-18: plan #165 aprobado; arquitectura = blueprints Temporal + Supabase + fleet + Graphity + frontend, un VPS en contenedores, autohealing, US$20; sprint INICIADO el 2026-12-19; ADR-018 aceptado (PR #171)
- [Diseñador que guía al cliente](project_disenador_guia_cliente.md) — el agente de diseño también conversa y guía al cliente hacia un diseño de calidad; decisiones en #164
- [Equipos disponibles del cliente](project_equipos_disponibles_cliente.md) — preguntarlos antes del primer diseño; lista, texto o dispositivo nuevo; issue #192, E1 entra en el sprint (David, 2026-12-19): encargo A-T3e
- [Menos equipos, más criterio](feedback_menos_equipos_mas_criterio.md) — la menor cantidad de luces que logra el show, guiada por la emoción; pocas luces no es defecto
- [Foco por momento](project_foco_por_momento.md) — criterio de David: foco, qué esconder, atracción/distracción en cada momento; #160 cerrado (PR #161 y #162); piloto e2e en PR #159
- [Siempre en español](feedback_siempre_espanol.md) — todo texto visible en español; ojo tras leer docs en inglés
- [Suite completa no por cada cambio](feedback_suite_completa_no_por_cada_cambio.md) — correr los tests de lo tocado; test_plan_pdf tarda 7,5 min de 12; una suite completa por PR (propuesta sin confirmar)
- [Parche puntual, no reconvertir](feedback_parche_puntual_no_reconvertir.md) — error aislado en proceso largo → arreglar solo ese fragmento
- [David's Brain](project_davids_brain.md) — protocolo de agentes autónomos; plan maestro en el issue #200; en los sprints de VXL mergea y despliega Claude (D1)
- [Paralelización del sprint](project_paralelizacion_sprint.md) — 3 Sonnet en worktrees, Haiku para barridos, fork de sesión base; costos medidos el 2026-12-19
- [Marca VXL](project_marca_vxl.md) — VXL — Visual Xperience Lighting; marca solo en config/marca.json (ADR-015); perfiles vxl/neutra por show (ADR-016); F5 terminada (#141, #143, #145); tablero en issue #130
- [Otras consolas](project_otras_consolas.md) — lo genérico (MVR, planos, patch) sirve fuera de grandMA; issue #188; no nombrar programas a clientes hasta probarlos
- [Archivos de descarga del show](project_archivos_descarga_show.md) — sprint próximo, issue #181: fábrica de `.show` con onPC siempre abierta, plantilla maestra y Lua; falta elegir Windows o Wine; primero la prueba en una PC

## Consultar según el tema: rigging, motores, electricidad, logística y venta

- [Trusses siempre](feedback_trusses_siempre.md) — incluir truss del spec en todo MVR/3D; bridge gma3 no los importa
- [Blackbook Prolyte](reference_blackbook_prolyte.md) — fuente técnica de truss/rigging; md verificado en main (PR #13)
- [Truss sin fabricante](project_truss_sin_fabricante.md) — acero sin tabla; tipos por show en truss_types (PR #21); casi siempre sobre gente
- [Objetivo del sistema](project_objetivo_sistema.md) — todo apunta a documentación del show lista para que los técnicos solo ejecuten
- [Planos CAD](project_planos_cad.md) — DXF desde el spec con ezdxf; PDF imprimir B/N, pantalla fondo negro, color (PR #30); solo lo nuestro sin público, símbolo por familia de punto (PR #101)
- [Criterio margen WLL](project_criterio_margen_wll.md) — motor ref. D8 1000 kg; margen 1,25; opción A sobre personas (ADR-002); diseñador v1 (ADR-004) + --apply PR #28 + asimétricas PR #37 (main)
- [Librería truss Prolyte](project_libreria_truss_prolyte.md) — 186 GDTF Prolyte@ (aluminio + _NEGRO) desde DWG oficiales (ODA→DXF R12), PR #33 mergeado, ADR-005; aluminio y negro verificados en onPC
- [Motor 3D de referencia](project_motor_3d.md) — ChainMaster D8 1000 kg, 25 GDTF, cadena fija; #38 y #41 mergeados (puntos 6,4 m, puntero CLAUDE.md), ADR-006; fuera del show de pruebas
- [Alcance rigging vs Braceworks](project_alcance_rigging_vs_braceworks.md) — sin tablas Prolyte ni apilados; pre-rigging pendiente; colores en otra sesión; bridas #44 verificado
- [Marcos inclinables](project_marcos_inclinables.md) — círculos y pantallas que se inclinan; envolvente sin celdas, vaivén con 3 motores, MA2 y MA3, ADR-008
- [Pre-rigging](project_pre_rigging.md) — ADR-009: v1 #62, docs #64, v2 #65 mergeados; un solo nivel; motores 2000 kg, H52V; 1000 kg si la carga lo permite, menos motores primero (#102, PR #104 mergeado)
- [Plan autónomo marcos + pre-rigging](project_plan_autonomo_marcos_prerigging.md) — plan por etapas en docs/investigacion; permisos de merge y MA3 de pruebas; leer antes de seguir
- [Show de ejemplo para clientes](project_show_ejemplo_clientes.md) — E11: spec+rider (#68); show MA3 completo y documentado, PR #85 mergeado; falta LAMP ON con DMX y CTO Mini-B
- [Manual para agentes de IA](project_manual_agentes.md) — E12 hecha (#63 manual, #67 fricciones de la prueba con agente nuevo); ambas consolas
- [Piezas Prolyte reales](project_piezas_prolyte_reales.md) — todo diseño con piezas de catálogo; largos siempre armables; show de prueba a H40V
- [Térmica por estructura](project_termica_por_estructura.md) — estructura entera en una térmica (puede compartir); arranque de a 4; consumo R/S/T por momento
- [Datos eléctricos genéricos](project_datos_electricos_genericos.md) — D8 1 t: 1,1 kW · 3,1 A · arranque 15,5 A, GENÉRICO autorizado por David hasta la placa
- [Círculos concéntricos](project_circulos_concentricos.md) — vaivén opuesto, misma altura; pausas por ciclo D8 (opción A); #75 cerrado, generador en main (#95)
- [Librería de movimientos](project_libreria_movimientos.md) — issue #77 con inventario LIB-01..05 y ubicaciones; sumar diseños nuevos ahí; LIB-06..12 (video de aros) programadas en el show MA3 «Biblioteca de Efectos» (PR #116 mergeado), falta que David apruebe cuáles
- [Skill diseño de iluminación](project_skill_diseno_iluminacion.md) — diseñar+revisar, en el repo, con librería de movimientos, strobe ≤3 Hz; #76 y skill grandma3 #78 mergeados
- [Plan de cableado](project_cableado_plan.md) — #94, ADR-013: C1 (#98) y C2 (#99) mergeadas; faltan C3–C4; criterios de David del 2026-12-13 (60 %/65 %, cadenas, parantes, largos; DMX: 24 por cadena, corte de señal en motores, #109 y #112)
- [Layher en 3D](reference_layher_3d.md) — fuentes de piezas del escenario Layher (Revit oficial, 3D Warehouse); ver issue #17
- [Medidas de escenarios Layher AR](reference_medidas_escenarios_layher_ar.md) — módulo 2,57 m, laterales, trasera, techos; incorporarlo al sistema = issue #100, diferido hasta OK
- [Posición real de los motores](project_posicion_real_motores.md) — PSN hacia el MArker probado en onPC (2026-12-13, PR #108); plan por etapas en el issue #110, diferido hasta el OK de David; objetivo: detectar fallas; solución elegida: ESP32 + sensor de corriente por motor + contactor general cada 4, en pausa
- [Baúles y camiones](project_baules_y_camiones.md) — etiquetas #105 y plan de carga #106 por paredes con peso por eje en PR #117 y #121 (ids por rubro, MOTOR) mergeados; tamaño #120; LED #107; falta medir baúles reales y tara de camiones
- [Servicios a distancia](project_servicios_remotos.md) — vender por internet sin equipos ni operación; catálogo + precios por región en docs/negocio (2026-12-17)
- [Librerías de luces](reference_librerias_de_luces.md) — dónde está el material de David: MA2 instalada legible con ~11.200 modelos; consumo y peso salen del fabricante

# E03-L1-02 · Ficha de infraestructura, accesos y despliegue

**Quién:** Ari Araya (infraestructura y nube).  
**Para:** lámina 1 (mapa de integración). Cuenta EDT **6**.  
**Corte:** cierre del piloto, **9 de diciembre de 2026**.  
**Uso:** Giannina traspasa esto al nodo “Privacidad, accesos y despliegue” y a la base técnica. No es arquitectura de servidores ni Excel de gasto (eso es E03-L2-01).

---

## Dónde se inserta en la organización

La nube no es un producto aparte. Es el **piso** sobre el que corren inventario, tablero, tickets e informe. El técnico carga estados **por lote** cuando no hay señal; la aplicación vive en un ambiente del piloto; dirección ve el tablero; el patrocinador recibe el **reporte**, no la base. Cuando el técnico atiende tickets todos los días, eso ya es **operación**: el proyecto deja de desplegar alcance nuevo; infra sostiene lo ya puesto en marcha.

Flujo: terreno (lote) → ambiente del piloto → aplicativo (kits, tickets) → tablero / export del informe. En paralelo, Ari lee gasto y consumo en Excel y consola, quincenal. Secretos fuera de Git.

---

## Ambientes

| Ambiente | Para qué | Quién entra |
|---|---|---|
| Pruebas | Incrementos antes de aceptación | Equipo de desarrollo |
| Piloto (producción del caso) | Operación de **una** comunidad | Soporte local, dirección, el equipo según rol |

Hay dos ambientes. Lo que el técnico usa no es el de pruebas. Dominio y hosting del piloto son fijos/variables del techo; no se compra hardware en sitio.

---

## Roles de acceso (COBIT + minimización)

| Quién | Ve | No hace |
|---|---|---|
| Soporte / técnico local | Kits y tickets de su comunidad; carga por lote | Exportar la base de hogares |
| Dirección de la empresa social | Tablero e indicadores del piloto | Operar secretos ni la consola de nube |
| Patrocinador / donante | Informe periódico | La base ni el ambiente |
| Equipo de software | Código, ambientes, tablero de flujo | Subir datos reales de hogares al repo |
| Hogares | — | No usan la aplicación en esta fase |

Se guarda lo mínimo: comunidad, hogar, kit, estado. Sin fotos de menores. Alineado con ISO/IEC 27701 en el plan; no se recitan leyes de India.

---

## Despliegue y puesta en marcha

- Incremento con Definition of Done → pruebas → piloto. Nada a producción sin registro de cambios.
- El técnico puede **cargar o actualizar un kit sin sesión permanente**.
- Un kit dado de baja deja de contar como activo (el hosting no “resurrecta” el dato en el informe).
- Al 9 dic: traspaso operativo. Infra no abre un segundo ambiente ni un segundo punto de acopio.

---

## Hosting y control de consumo

- Hosting del aplicativo (app + base + respaldos) es **variable y directo**; dominio, casi fijo.
- Lectura **quincenal** (Excel + consola). Si la desviación acumulada supera **10 %** del techo, se detiene gasto **no comprometido**.
- Al corte Eva 2 (19 oct): API US$ 0; contingencia sin uso. C-05 no se construye sin autorización: no hay tope de API activo en el piloto cerrado.
- Distinguir: gasto de **puesta en marcha** (este proyecto) frente a gasto **recurrente** de operación (hosting que sigue después del 9 dic). Eso lo decide dirección; no es un segundo piloto.

---

## Qué no entra en la ventana (Eva 2, sin construir)

- GPU dedicado  
- Lago de datos / lakehouse empresarial  
- Hospedaje de un **modelo propio**  
- App ciudadana, segundo punto de acopio, servicio externo de reporte, fotografía en cada ticket  
- Canal de asistencia (C-05) **en producción** mientras no haya autorización; al cierre se informa como no construido en esta ventana  

La línea de datos del piloto sigue siendo la base del aplicativo más el export del informe.

---

## Qué debe verse en la lámina 1

Nodo **6 · Privacidad, accesos y despliegue** (ya está en el mapa de Giannina):

1. Roles de acceso  
2. Datos mínimos del hogar  
3. Ambiente en la nube  

Conexiones: terreno → lote → ambiente piloto; ambiente → inventario / tablero / tickets; informe → donantes (sin la base); frontera 9 dic → operación. Herramienta de control: Excel financiero y consola de nube (junto a Libre, Trello y registro de cambios).

# Plan: app para armar viajes con amigos

La pregunta que tiene que responder: "¿Y si nos vamos a Brasil en 2027? ¿Cuánto sale, dónde dormimos, qué hacemos?"

## Lo que ya existe
- CLI y app Streamlit que buscan alojamientos con Google Places API.
- `web/`: mapa con filtros (ciudad, barrio, radio, distancia al mar, no negociables). Primera ciudad: Chapadmalal.
- Referencia de formato: la guía "Bariloche y La Angostura 2027" (dos planes, itinerario, presupuesto, reservas, cuotas, mochila).

## Funciones pedidas
1. **Grupo:** lista grande de amigos; en cada viaje, cada uno es *confirmado*, *posible* o *no va*. La cantidad define qué capacidad de alojamiento buscar y recalcula el costo total y por persona (con y sin los posibles).
2. **No negociables:** baños, dormitorios, cercanía a la playa y otros, como filtros obligatorios. "Sin dato" se muestra aparte, nunca se inventa.
3. **Presupuesto:** vuelos, alojamiento, traslados, comida y actividades, como rango, con fecha y fuente de cada precio.
4. **Presentación:** link para compartir por WhatsApp y exportación a PDF.
5. **Actividades y reservas:** excursiones, restaurantes y bodegas, con precio según cuántos van.
6. **Filtro por edad y onda:** aventura o salida nocturna frente a cultural (iglesias, centro histórico).
7. **Preparativos:** mochila según destino y época, clima, registros obligatorios (por ejemplo, trekking).
8. **Promos:** bancos, aerolíneas y agencias, con fecha de vencimiento. Fuente a seguir: [El Chico de las Millas](https://elchicodelasmillas.com.ar/) (ofertas de vuelos, millas Smiles, bancos y billeteras). Enlazar, no copiar su contenido; consultar si ofrece feed o permite reutilizarlo.

## Etapas
| Etapa | Alcance | Necesita |
|---|---|---|
| 1 | Villa La Angostura e Itamambuca en el mapa | API key de Places; el CLI y `scripts/csv_to_web.py` |
| 2 | Viaje + amigos + presupuesto cargado a mano + link para compartir | Base de datos y login (por ejemplo, Supabase) |
| 3 | Itinerario, mochila, clima, checklist | API de clima; contenido por destino |
| 4 | Precios y promos actualizados, reservas | APIs de terceros o carga manual |

## Límites a tener en cuenta
- Los datos de Chapadmalal son una foto del 20/12/2026 sacada de la web de Google Maps; no se actualizan solos. Para escalar hay que usar la API oficial y revisar sus condiciones sobre guardar datos.
- Places no trae baños, capacidad ni precio por noche: habrá que cargarlos a mano (o que el grupo los complete al consultar).
- El CLI no calcula barrio ni distancia al mar; las ciudades nuevas salen sin esos filtros hasta agregarlo.
- La web es pública y muestra teléfonos tomados de fichas públicas; la lista de amigos tiene que ir detrás de un login.

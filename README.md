<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/report-ar-horizontal-oscuro.svg">
  <img src="img/report-ar-horizontal.svg" alt="Report-AR" width="360">
</picture>

# Report-AR · Vitrina del producto

**El parte de visita y el panel comercial para empresas con vendedores en la calle.**

Cada vendedor registra su visita desde el celular en menos de dos minutos, con la marca de su empresa, sin instalar nada ni usar contraseñas. La empresa ve todo en un panel: los partes del día, la cobertura de la cartera por vendedor y por zona, los contactos nuevos para validar y la descarga a Excel.

🌐 **[report-ar.com](https://www.report-ar.com/)** · 📊 [Excel o CRM para vendedores en la calle](https://www.report-ar.com/excel-o-crm-para-vendedores/) · ✉️ hola@report-ar.com

▶️ **[Probá la demo](https://www.report-ar.com/para/demo/)**: entrás como vendedor o como administrador, sin registrarte. Tenés tu propia copia con datos ficticios, que se borra sola a las 24 horas.

Este repositorio público es una **vitrina**: explica el producto y muestra cómo se ve, con una empresa de ejemplo. El código de la aplicación, la configuración de cada empresa, los datos y la infraestructura **no se publican aquí**.

## Cómo se ve

Las capturas son de la empresa de ejemplo **«Hornero Distribuidora»**: todos los nombres, clientes y productos son inventados.

### En el celular del vendedor

| Nuevo parte y novedades | Líneas, monto y próximo paso | Mis clientes |
|---|---|---|
| <img src="img/app-nuevo-parte-600.webp" alt="Formulario de nuevo parte con las novedades del mes" width="240"> | <img src="img/app-parte-lineas-monto-600.webp" alt="Parte con líneas de producto, monto estimado y próximo paso" width="240"> | <img src="img/app-mis-clientes-600.webp" alt="Cartera del vendedor con último contacto y próximos pasos" width="240"> |

### En el panel de la empresa

<img src="img/panel-cobertura-1440.webp" alt="Panel: cobertura de la cartera por vendedor" width="720">

<img src="img/panel-cobertura-zona-1440.webp" alt="Panel: cobertura de la cartera por zona" width="720">

<img src="img/panel-por-validar-1440.webp" alt="Panel: contactos cargados por vendedores, pendientes de validación" width="720">

## Qué hace

**Para el vendedor**
- Entra con un enlace personal desde el navegador del celular. Si lo pierde, desde el panel se le genera uno nuevo y el anterior deja de funcionar.
- Carga el parte tocando opciones, con el monto en pesos o, si hace falta, en dólares, y si prefiere, con un audio.
- Corrige o completa su parte dentro del plazo que defina la empresa.
- Ve su cartera, el historial de cada cliente y sus próximos pasos, y marca cada próximo paso como hecho cuando lo cumple. Su lista muestra primero lo pendiente y después los clientes que hace más tiempo no visita.
- Recibe las novedades del mes en la misma app y, si la empresa quiere, las reenvía a sus clientes por WhatsApp con la imagen y el texto.
- Tiene su propia ayuda dentro de la app. Si usa una IA como ChatGPT, Gemini o Claude, con un toque copia la guía y le consulta sus dudas.

**Para la empresa**
- Panel con los partes, la cobertura por vendedor y por zona, y la descarga de todos los partes a Excel.
- Quién quedó sin visitar: la cartera se ordena por el contacto más antiguo o por los menos contactados, también filtrando por vendedor.
- La cartera es de la empresa: cada cliente se asigna a uno o varios vendedores, se carga y actualiza desde una planilla, y los contactos nuevos entran solo con su visto bueno.
- Si un vendedor se va, se lo da de baja sin perder sus partes.
- Puede anular un parte con un motivo: deja de contar en los números, pero no se borra.
- Las preguntas del parte, las líneas de producto, las zonas y las monedas se configuran para cada empresa, y las líneas de producto las actualiza la empresa desde el panel cuando cambia su oferta.

**Límite declarado:** necesita conexión para guardar el parte.

## Para quién es

Para cualquier organización comercial con vendedores, viajantes o representantes que visitan a sus clientes: distribuidoras y mayoristas, fabricantes con fuerza de ventas propia y agencias y representantes con varias marcas. Las preguntas del parte, las líneas de producto, las zonas y las monedas se configuran para cada empresa, así que se adapta a cada rubro.

## Cómo está pensado

- **Un producto, una instancia por empresa.** El núcleo no conoce a ningún cliente: preguntas, zonas, marcas y contenidos se leen de la configuración de cada empresa. Cada una tiene su propia dirección, su propia base de datos y su propia marca.
- **Formulario declarativo.** Los campos del parte se definen en la configuración, no en el código.
- **Privacidad por diseño.** No se registra la ubicación de los vendedores ni su IP. Los datos, los audios y los accesos viven fuera de la carpeta pública del servidor.
- **Los datos son de la empresa.** Respaldo cifrado diario y descarga completa a Excel en cualquier momento.
- **Simple de mantener.** PHP 8.3 sin framework y JavaScript sin librerías; SQLite como base de cada empresa.
- **Versiones verificadas.** Cada pedido se analiza antes de construir y cada versión se verifica antes de publicarla. Versión actual: **0.17.0** (2026-12-16). Las capturas son de una versión anterior.

## Autoría

**[Lumnek](https://lumnek.de)** · Pablo A. Churín origina y dirige el producto, define sus criterios, analiza los pedidos de los clientes y valida cada versión antes de publicarla. Las herramientas de IA colaboran en la implementación, las pruebas y la documentación bajo su dirección.

## In English

**Report-AR** is a mobile-first web app for any sales organization whose reps or traveling salespeople visit their clients, in any industry. Each rep logs a visit from their phone in under two minutes, branded with their own company, with no install and no passwords. The company sees everything in a dashboard: daily reports, portfolio coverage by rep and by area, new contacts to validate and Excel export. You can [try the demo](https://www.report-ar.com/para/demo/) as a rep or as an administrator, without signing up (in Spanish; each visitor gets a private copy with fictitious data that is deleted after 24 hours). This public repository is a showcase with a fictitious sample company; the application code, client configuration and data are not published here. Built by [Lumnek](https://lumnek.de).

## Licencia

Todos los derechos reservados. Ver [LICENSE](LICENSE).

# Criterios de publicación y privacidad

Esta vitrina muestra el producto sin publicar información operativa ni identificar clientes.

## Contenido permitido

- Descripción del producto, tal como figura en las páginas públicas de report-ar.com.
- Principios de diseño y de arquitectura, sin detalles que faciliten un ataque.
- Capturas de la empresa de ejemplo «Hornero Distribuidora», con datos inventados.
- Marca propia: Report-AR y Lumnek.

## Contenido excluido

- Nombres, marcas, contenidos, capturas o datos de clientes.
- Código de la aplicación, configuración de empresas y rutas de acceso.
- Credenciales, claves, tokens, enlaces personales de vendedores y enlaces privados de la demo.
- Respaldos, exportaciones de base y registros de actividad.

## Regla de honestidad

La vitrina afirma solo lo que el producto hace hoy y lo que ya dice el sitio público. Si una función depende de la configuración de cada empresa, se dice.

## Publicación de cambios

Cada cambio se revisa antes de publicar con `python tests/publication-check.py`. Borrar un archivo en un commit no lo quita del historial: si algo no debía publicarse, limpiarlo requiere una acción expresa, y terceros pueden haber guardado copias. Una revisión no garantiza la ausencia total de riesgos.

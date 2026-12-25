# Navidad para Vaquerita 🎄🤠

Regalo interactivo para Merci, firmado por El Comisario. Incluye una caja animada, tres mensajes, fábrica de regalos, elección de sushi/alitas/helado, cupón PNG descargable y carta final. Diseño adaptable al teléfono, navegación por teclado y respeto a la preferencia de movimiento reducido.

## Probar en Streamlit

Desde esta carpeta, con Python 3.11 o 3.12:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

En macOS/Linux usa `.venv/bin/python` en lugar de `.venv\Scripts\python`.

## Cambiar las frases

Edita **textos.json** con VS Code o cualquier editor. Ahí están nombres, firma, mensajes, opciones, planes y carta. Cambia el texto entre comillas y conserva comas, llaves y corchetes. Para incluir comillas dentro de una frase escribe `\"`. Puedes añadir o quitar párrafos en `carta.parrafos` y mensajes en las listas `mensajes`; conserva los tres planes y las cuatro opciones para mantener el diseño previsto. Recarga Streamlit para ver los cambios.

La carta usa `nombre` y `apodo` en algunos puntos; las frases que mencionan nombres directamente también deben editarse si cambias de destinataria.

**La vista previa es una copia:** tras editar textos o diseño, ejecuta `python crear_preview.py` para actualizar `vista_previa.html`. Ábrela con doble clic en un navegador. No requiere instalar Streamlit ni internet; sirve para revisar toda la experiencia, incluido el cupón.

## Subir a GitHub y publicar

1. Crea un repositorio en tu cuenta de GitHub y sube el contenido de esta carpeta, conservando `frontend/` y `.streamlit/`. No subas `.venv/`.
2. En https://share.streamlit.io/ conecta tu cuenta de GitHub y crea una app desde ese repositorio.
3. Selecciona la rama correspondiente y **app.py** como archivo principal. Usa Python 3.11 si te pide elegir una versión.
4. Despliega, abre el enlace y prueba el recorrido desde tu teléfono antes de enviarlo.

Si subes la carpeta completa en vez de su contenido, indica `navidad_vaquerita/app.py` como entrada. No requiere claves, base de datos ni servicios de pago. Un repositorio público permite leer los textos; elige la visibilidad de acuerdo con lo que quieras compartir.

La selección de comida se guarda solo en la sesión de navegación cuando el navegador lo permite. No se envía al Comisario ni realiza un pedido de comida: Merci debe mandarte el cupón por su chat habitual. No hay rastreo, formularios ni audio. Los dibujos son CSS y emojis, sin descargas externas.

## Archivos

- `app.py`: entrada para Streamlit.
- `textos.json`: textos editables.
- `frontend/index.html`: diseño e interacciones; componente local sin necesidad de compilar JavaScript.
- `.streamlit/config.toml`: tema.
- `requirements.txt`: versión de Streamlit fijada para reproducibilidad.
- `crear_preview.py`: genera una vista previa autónoma con los textos actuales.
- `vista_previa.html`: vista previa lista para abrir.

El componente utiliza el protocolo oficial de componentes v1 (render, ready y ajuste de altura), evitando una zona de desplazamiento interna fija. Referencia: https://docs.streamlit.io/develop/concepts/custom-components/components-v1

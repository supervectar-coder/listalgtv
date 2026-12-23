# listalgtv – actualización automática de APSATTV

Este repositorio descarga la lista pública `https://www.apsattv.com/eslg.m3u`
y guarda una copia como `eslg.m3u`.

## Instalación

1. Crea un repositorio de GitHub llamado **listalgtv**.
2. Sube al repositorio `actualizar_apsattv.py` y la carpeta `.github/workflows/`.
3. En GitHub, abre **Settings → Actions → General** y comprueba que las acciones tienen permiso para ejecutarse.
4. En **Settings → Actions → General → Workflow permissions**, selecciona **Read and write permissions**.
5. Abre la pestaña **Actions**, elige **Actualizar lista APSATTV** y pulsa **Run workflow** para probarlo.

La automatización se ejecuta cada seis horas. El archivo `eslg.m3u` aparecerá en la raíz del repositorio después de la primera ejecución correcta.

## URL para el reproductor

Cuando la primera ejecución termine correctamente, usa esta dirección en el HTML:

`https://raw.githubusercontent.com/TU_USUARIO/listalgtv/refs/heads/main/eslg.m3u`

Sustituye `TU_USUARIO` por tu nombre de usuario de GitHub.

**Nota:** esta automatización conserva los enlaces de los canales tal como aparecen en la lista original. No elimina ni resuelve redirecciones.

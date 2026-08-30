# Reporte de Conflicto de Git

## 1. ¿Cómo se provocó el conflicto?
El conflicto se generó de manera intencional al modificar la misma línea del archivo `main.py` en dos ramas distintas (`main` y `test-conflicto`) de forma concurrente antes de intentar un `git merge`.

## 2. Mensaje de error de Git
Al ejecutar el comando `git merge test-conflicto`, el sistema indicó lo siguiente:
> Auto-merging main.py
> CONFLICT (content): Merge conflict in main.py
> Automatic merge failed; fix conflicts and then commit the result.

## 3. ¿Cómo se resolvió?
1. Se abrió el archivo `main.py` en el editor para revisar las líneas en conflicto delimitadas por Git.
2. Se seleccionó manualmente la versión definitiva del código eliminando las marcas de texto redundantes.
3. Se añadió el archivo modificado al área de preparación (`git add main.py`) y se finalizó el proceso con un commit de resolución.
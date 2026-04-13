# Pruebas de Vulnerabilidad del Proyecto

## Propósito
Identificar y documentar riesgos de seguridad básicos en la API `Campuslands Computer Control`.

## Estructura recomendada de información de pruebas

1. Objetivo
   - Descripción del propósito de las pruebas.
2. Alcance
   - Endpoints y módulos evaluados.
3. Entorno
   - Versión de Python, dependencias, base de datos, variables relevantes.
4. Metodología
   - Pruebas manuales realizadas.
   - Pruebas automáticas ejecutadas.
5. Casos de prueba
   - Identificador del caso.
   - Descripción.
   - Entrada.
   - Resultado esperado.
   - Resultado real.
6. Hallazgos
   - Vulnerabilidades detectadas.
   - Impacto.
7. Recomendaciones
   - Acciones sugeridas para mitigar los riesgos.
8. Conclusión
   - Resumen y próximos pasos.

## Contenido de esta carpeta

- `manual_test_report.md`: Informe de pruebas manuales.
- `automatic_test_report.md`: Resultados de pruebas automáticas.
- `automatic_tests.py`: Script pytest con las pruebas automáticas básicas.

## Cómo ejecutar las pruebas automáticas

1. Asegúrate de estar en la raíz del proyecto `c:\Users\robin\Desktop\proyecto`.
2. Instala dependencias si no están instaladas:
   ```bash
   c:/Users/robin/Desktop/proyecto/.venv/Scripts/python.exe -m pip install fastapi sqlalchemy pydantic pytest httpx starlette
   ```
3. Ejecuta:
   ```bash
   c:/Users/robin/Desktop/proyecto/.venv/Scripts/python.exe -m pytest security_tests/automatic_tests.py
   ```

## Nota
Las pruebas documentadas se enfocan en controles de acceso, manejo de errores, validación de datos y flujo de asignación de recursos.

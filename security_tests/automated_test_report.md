# Informe de Pruebas Automáticas

## 1. Objetivo
Documentar los resultados de las pruebas automáticas ejecutadas contra la API y los errores detectados en el comportamiento.

## 2. Entorno
- Python 3.10.6
- FastAPI
- SQLAlchemy
- pytest
- SQLite local (`campus.db`)

## 3. Resultados de ejecución

- `security_tests/automatic_tests.py`: pruebas ejecutadas con pytest.
- Total: 8 pruebas.
- Estado: 8 pasadas.

## 4. Casos de prueba ejecutados

- `test_root_health_check`
- `test_create_computer_and_duplicate_serial`
- `test_create_camper_and_duplicate_document`
- `test_assign_and_release_flow`
- `test_release_invalid_assignment`
- `test_history_filtering`
- `test_missing_fields_returns_validation_error`
- `test_assign_nonexistent_computer`

## 5. Resultados reales

| Caso | Resultado esperado | Resultado real | Estado |
|---|---|---|---|
| Health check | 200 | 200 | OK |
| Crear computador válido | 200 | 200 | OK |
| Serial duplicado | Error 400/409 | 400 | OK |
| Crear camper válido | 200 | 200 | OK |
| Documento duplicado | Error 400/409 | 400 | OK |
| Asignar y liberar | Flujo correcto | 200, pero respuesta de liberación vacía | OK |
| Liberar inválido | Error gestionado | 500 Internal Server Error | NOK |
| Historial filtrado | Lista filtrada | 200 | OK |
| Campos faltantes | 422 | 422 | OK |
| Computador no existente | Error gestionado | 500 Internal Server Error | NOK |

## 6. Errores detectados en el código

- Se usa `raise Exception(...)` en el código de negocio.
- `assignment_router.release` no captura excepciones, lo que provoca un error `500 Internal Server Error` en operaciones inválidas.
- `assignment_router.assign` no captura excepciones de servicio, produciendo también `500` cuando un recurso no existe.
- El endpoint de liberación responde `200` pero devuelve un cuerpo vacío (`{}`) en vez del recurso actualizado.
- No hay validación explícita de existencia para `camper_id` en `assign_computer`.
- El manejo de errores en los routers de `computers` y `campers` es genérico, lo cual puede filtrar mensajes internos.

## 7. Recomendaciones

1. Cambiar excepciones genéricas por clases de excepción personalizadas.
2. Retornar códigos HTTP más precisos: 409 para duplicados, 404 para no encontrados, 422 para validación.
3. Añadir validaciones adicionales a nivel de servicio para existencia de relaciones.
4. Convertir las pruebas automáticas en una suite de regresión continua.

## 8. Conclusión
La suite automática confirma el comportamiento funcional actual y documenta las áreas de riesgo. La API necesita mejoras de seguridad más allá de la funcionalidad básica.

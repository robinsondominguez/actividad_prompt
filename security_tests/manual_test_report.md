# Informe de Pruebas Manuales

## 1. Objetivo
Verificar manualmente la seguridad de los endpoints principales de la API y confirmar los riesgos básicos detectados en el código.

## 2. Alcance
- `GET /`
- `POST /computers`
- `GET /computers`
- `POST /campers`
- `GET /campers`
- `POST /assignments`
- `POST /assignments/release/{assignment_id}`
- `GET /assignments/history`

## 3. Entorno
- Python 3.10.6
- FastAPI
- SQLAlchemy
- SQLite local (`campus.db`)
- Dependencias instaladas en `.venv`

## 4. Metodología
Se realizaron pruebas mediante llamadas directas a los endpoints usando curl o cliente HTTP, revisando:
- Validación de entrada
- Manejo de errores
- Control de datos duplicados
- Flujo de asignación y liberación
- Exposición de mensajes de error

## 5. Casos de prueba

### Caso 1: Health check
- Entrada: `GET /`
- Esperado: 200 OK, mensaje de estado.
- Real: 200 OK.

### Caso 2: Crear computador válido
- Entrada: `POST /computers` con payload válido.
- Esperado: 201/200 OK y datos del computador.
- Real: 200 OK, crea computador.

### Caso 3: Crear computador duplicado
- Entrada: mismo `serial` que uno existente.
- Esperado: error de validación/409.
- Real: error 400 con `detail` del mensaje interno.

### Caso 4: Crear camper válido
- Entrada: `POST /campers` con payload válido.
- Esperado: 201/200 OK y datos del camper.
- Real: 200 OK, crea camper.

### Caso 5: Crear camper duplicado
- Entrada: mismo `document` que uno existente.
- Esperado: error de validación/409.
- Real: error 400 con `detail` del mensaje interno.

### Caso 6: Asignar computador ya en uso
- Entrada: asignar un computador dos veces.
- Esperado: rechazo con error específico.
- Real: error 400 con mensaje "No disponible".

### Caso 7: Liberar asignación inválida
- Entrada: `POST /assignments/release/9999` o liberar asignación ya cerrada.
- Esperado: error 400.
- Real: error 500/400 dependiendo de la excepción.

### Caso 8: Consultar historial con filtro
- Entrada: `GET /assignments/history?computer_id=1`
- Esperado: lista filtrada.
- Real: funciona.

## 6. Hallazgos

- No existe autenticación ni autorización en ningún endpoint.
- Se expone `detail` de errores genéricos, lo que puede filtrar información interna.
- La validación de esquemas es mínima, no hay restricciones de longitud ni formato.
- `POST /assignments` no verifica que `camper_id` exista antes de crear la asignación.
- `release` no valida que la asignación pertenezca a un recurso activo antes de devolver error.
- La API permite crear datos sin control adicional en rutas públicas.

## 7. Recomendaciones

- Implementar autenticación/autorization en todos los endpoints.
- Reemplazar el manejo genérico de `Exception` por errores específicos.
- Validar existencia de `camper_id` y `computer_id` antes de asignaciones.
- Aplicar restricciones de esquema en Pydantic (longitud, regex).
- Normalizar respuestas de error sin exponer trazas o mensajes internos.

## 8. Conclusión
La aplicación funciona, pero presenta riesgos claros de seguridad por la falta de control de acceso, validación insuficiente y manejo de excepciones. Se recomienda priorizar las mejoras de seguridad antes de exponer la API a un entorno de producción.

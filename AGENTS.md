# Instrucciones para agentes

## Reglas de Pylint

El bloque `91` corresponde a las reglas propias de Develogers. Asigna a cada
regla nueva un número disponible en ese bloque y usa la categoría de Pylint
que corresponda.

Las reglas de Develogers tienen prioridad en este fork. Si una regla de OCA
contradice una convención de Develogers, identifica ambas reglas y reproduce
un caso concreto antes de decidir si conviene ajustar el alcance, configurar
una excepción o modificar la regla. Conserva el código, el identificador y el
comportamiento de las reglas de OCA compatibles con Develogers.

## Asuntos de los commits

Si un commit afecta reglas de Pylint, incluye todos sus códigos en el asunto
después del tipo de cambio. Separa varios códigos con coma y espacio. Esto
aplica a cambios en la implementación, configuración, documentación o pruebas
de esas reglas.

- `[FIX] C9101 Skip ambiguous model names in filename checks`
- `[IMP] C9101, C9102 Update rule activation`

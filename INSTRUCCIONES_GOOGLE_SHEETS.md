# 📋 Instrucciones para Configurar Google Sheets Integration

## 🎯 Objetivo
Esta guía te ayudará a configurar correctamente la integración entre tu Sistema de Turnos de Carga y Google Sheets usando Google Apps Script.

## 📝 Pasos para la Configuración

### 1. Crear Google Apps Script

1. **Accede a Google Apps Script:**
   - Ve a [script.google.com](https://script.google.com)
   - Haz clic en "Nuevo proyecto"

2. **Configurar el Script:**
   - Borra el código predeterminado
   - Copia y pega el código completo del archivo `google-apps-script.js`
   - Cambia el nombre del proyecto a "Sistema Turnos Carga"

### 2. Configurar Google Sheets

1. **Crear una nueva hoja de cálculo:**
   - Ve a [sheets.google.com](https://sheets.google.com)
   - Crea una nueva hoja de cálculo
   - Nómbrala "Sistema de Turnos de Carga"

2. **Obtener el ID de la hoja:**
   - En la URL de tu hoja, copia el ID (parte entre `/d/` y `/edit`)
   - Ejemplo: `https://docs.google.com/spreadsheets/d/ABC123DEF456/edit`
   - El ID sería: `ABC123DEF456`

### 3. Configurar el Script

1. **Actualizar configuración:**
   ```javascript
   const SPREADSHEET_ID = 'TU_ID_AQUI'; // Reemplazar con tu ID real
   const SHEET_NAME = 'TurnosCarga'; // Puedes cambiar el nombre si quieres
   ```

2. **Guardar el proyecto:**
   - Presiona `Ctrl+S` o `Cmd+S`
   - Dale un nombre al proyecto

### 4. Desplegar como Aplicación Web

1. **Configurar despliegue:**
   - Haz clic en "Desplegar" > "Nueva implementación"
   - En "Tipo", selecciona "Aplicación web"
   - Configuración recomendada:
     - **Descripción:** "API Sistema Turnos v1.0"
     - **Ejecutar como:** "Yo (tu email)"
     - **Quién tiene acceso:** "Cualquier usuario"

2. **Autorizar permisos:**
   - Haz clic en "Implementar"
   - Autoriza los permisos necesarios
   - Copia la **URL de la aplicación web** que se genera

### 5. Configurar en el Sistema HTML

1. **Abrir el sistema:**
   - Abre el archivo `sistema-turnos.html` en tu navegador
   - Ve a la sección "Configuración"

2. **Pegar la URL:**
   - En el campo "URL del Google Apps Script"
   - Pega la URL que copiaste en el paso anterior
   - Haz clic en "Guardar URL"

3. **Probar la conexión:**
   - Haz clic en "Probar Conexión"
   - Deberías ver un mensaje de éxito

## 🔧 Solución de Problemas Comunes

### ❌ Error: "No se puede conectar"

**Posibles causas y soluciones:**

1. **URL incorrecta:**
   - Verifica que hayas copiado la URL completa
   - Debe terminar en `/exec`

2. **Permisos no autorizados:**
   - Vuelve a Google Apps Script
   - Ve a "Ejecutar" > "probarScript"
   - Autoriza los permisos si se solicita

3. **Script no desplegado:**
   - Verifica que hayas hecho "Nueva implementación"
   - Asegúrate de seleccionar "Aplicación web"

### ❌ Error: "Spreadsheet not found"

1. **ID incorrecto:**
   - Verifica el SPREADSHEET_ID en el script
   - Copia nuevamente el ID desde la URL de tu hoja

2. **Permisos de la hoja:**
   - Asegúrate de que la cuenta del script tenga acceso
   - Considera hacer la hoja "editable por cualquiera con el enlace"

### ❌ Los datos no aparecen en Sheets

1. **Revisar logs:**
   - En Google Apps Script, ve a "Ejecuciones"
   - Revisa si hay errores en las últimas ejecuciones

2. **Nombre de hoja:**
   - Verifica que SHEET_NAME coincida con el nombre real
   - Por defecto es "TurnosCarga"

## 🧪 Probar la Integración

### Prueba Manual en Apps Script:
1. En Google Apps Script, selecciona la función `probarScript`
2. Haz clic en "Ejecutar"
3. Revisa que se creen datos de prueba en tu hoja

### Prueba desde el Sistema:
1. Llena el formulario de solicitud de turno
2. Envía la solicitud
3. Verifica que aparezca en Google Sheets

## 📊 Estructura de Datos en Sheets

El sistema creará automáticamente las siguientes columnas:

| Columna | Descripción |
|---------|-------------|
| Fecha/Hora Registro | Timestamp de cuando se creó |
| Número Turno | Número único del turno |
| Estado | pendiente/aprobado/rechazado |
| Fecha Carga | Fecha programada para la carga |
| Razón Social Transporte | Empresa de transporte |
| CUIT Transporte | CUIT de la empresa |
| ... | (y todos los demás campos del formulario) |

## 🎨 Formato Automático

El script aplica formato condicional automáticamente:
- 🟢 **Verde:** Estados "aprobado"
- 🟡 **Amarillo:** Estados "pendiente"  
- 🔴 **Rojo:** Estados "rechazado"

## 🔄 Actualizaciones del Script

Si necesitas actualizar el script:
1. Modifica el código en Google Apps Script
2. Guarda los cambios
3. Ve a "Desplegar" > "Administrar implementaciones"
4. Haz clic en el ícono de lápiz para editar
5. Cambia la versión a "Nueva versión"
6. Haz clic en "Implementar"

## 📞 Contacto y Soporte

Si tienes problemas:
1. Revisa los logs en Google Apps Script
2. Verifica la consola del navegador (F12)
3. Asegúrate de que todos los permisos estén autorizados

## ✅ Lista de Verificación

- [ ] Google Apps Script creado y código copiado
- [ ] SPREADSHEET_ID configurado correctamente
- [ ] Script desplegado como aplicación web
- [ ] URL copiada e ingresada en el sistema
- [ ] Conexión probada exitosamente
- [ ] Formulario probado con datos reales
- [ ] Datos aparecen correctamente en Google Sheets

¡Una vez completados estos pasos, tu sistema estará completamente integrado con Google Sheets! 🎉
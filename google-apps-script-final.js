/**
 * Google Apps Script para Sistema de Turnos de Carga - Piedra Grande
 * VERSIÓN FINAL CORREGIDA
 */

// Función que obtiene la configuración (más robusta)
function getConfig() {
  return {
    SPREADSHEET_ID: '1ebRR49EnFTs0kbTimuqWHqfKTSRC_f_Gnb24gA4lMZw',
    SHEET_NAME: 'Sistema de turnos de Carga Piedra Grande'
  };
}

/**
 * Función principal que maneja las solicitudes POST
 */
function doPost(e) {
  try {
    console.log('📝 Función doPost ejecutada');
    
    // Verificar si e y e.postData existen
    if (!e || !e.postData || !e.postData.contents) {
      console.log('⚠️ No hay datos POST - posible ejecución manual');
      return createResponse({ 
        status: 'error', 
        message: 'No se recibieron datos POST. Esta función debe ser llamada desde una petición HTTP POST.' 
      });
    }

    console.log('📝 Recibiendo datos:', e.postData.contents);
    
    // Parsear los datos JSON
    let data;
    try {
      data = JSON.parse(e.postData.contents);
    } catch (parseError) {
      console.error('❌ Error al parsear JSON:', parseError);
      return createResponse({ 
        status: 'error', 
        message: 'Error al parsear datos JSON: ' + parseError.toString() 
      });
    }
    
    // Si es un test, responder inmediatamente
    if (data.test) {
      console.log('🧪 Test de conexión recibido');
      return createResponse({ 
        status: 'success', 
        message: 'Test exitoso - Conexión funcionando correctamente con Piedra Grande',
        timestamp: new Date().toISOString()
      });
    }
    
    // Procesar la solicitud de turno
    const result = procesarSolicitudTurno(data);
    
    return createResponse(result);
    
  } catch (error) {
    console.error('❌ Error en doPost:', error);
    return createResponse({ 
      status: 'error', 
      message: 'Error del servidor: ' + error.toString() 
    });
  }
}

/**
 * Función GET para pruebas
 */
function doGet(e) {
  console.log('📝 Función doGet ejecutada');
  return createResponse({ 
    status: 'success', 
    message: 'Google Apps Script funcionando correctamente para Piedra Grande',
    timestamp: new Date().toISOString(),
    info: 'Este endpoint responde a peticiones GET. Para enviar datos, use POST.'
  });
}

/**
 * Procesa una solicitud de turno y la guarda en Google Sheets
 */
function procesarSolicitudTurno(data) {
  try {
    console.log('🚛 Procesando solicitud de turno:', data.numeroTurno);
    
    // Verificar que tenemos datos mínimos
    if (!data.numeroTurno) {
      throw new Error('Datos incompletos: falta número de turno');
    }
    
    // Abrir o crear la hoja de cálculo
    const sheet = abrirOCrearHoja();
    
    // Preparar los datos para insertar
    const fila = prepararDatosFila(data);
    
    // Insertar la fila
    sheet.appendRow(fila);
    
    // Aplicar formato si es necesario
    aplicarFormato(sheet);
    
    console.log('✅ Solicitud guardada exitosamente en Piedra Grande');
    
    return {
      status: 'success',
      message: 'Solicitud registrada correctamente en Google Sheets - Piedra Grande',
      numeroTurno: data.numeroTurno,
      timestamp: new Date().toISOString(),
      sheetUrl: sheet.getParent().getUrl()
    };
    
  } catch (error) {
    console.error('❌ Error al procesar solicitud:', error);
    throw error;
  }
}

/**
 * Abre la hoja existente o crea una nueva con encabezados
 */
function abrirOCrearHoja() {
  try {
    const config = getConfig();
    console.log('📊 Usando configuración:', config);
    
    // Abrir la hoja de cálculo específica de Piedra Grande
    let spreadsheet;
    try {
      spreadsheet = SpreadsheetApp.openById(config.SPREADSHEET_ID);
      console.log('📊 Hoja de Piedra Grande abierta correctamente');
    } catch (openError) {
      console.error('❌ Error al abrir hoja de Piedra Grande:', openError);
      throw new Error('No se pudo acceder a la hoja de Google Sheets. Verifica el ID: ' + config.SPREADSHEET_ID);
    }
    
    // Buscar la hoja por nombre o crearla
    let sheet = spreadsheet.getSheetByName(config.SHEET_NAME);
    
    if (!sheet) {
      sheet = spreadsheet.insertSheet(config.SHEET_NAME);
      console.log('📋 Nueva hoja creada:', config.SHEET_NAME);
      crearEncabezados(sheet);
    }
    
    // Verificar si necesita encabezados
    if (sheet.getLastRow() === 0) {
      crearEncabezados(sheet);
    }
    
    return sheet;
    
  } catch (error) {
    console.error('❌ Error al abrir/crear hoja:', error);
    throw new Error('No se pudo acceder a Google Sheets: ' + error.toString());
  }
}

/**
 * Crea los encabezados de la hoja
 */
function crearEncabezados(sheet) {
  try {
    const encabezados = [
      'Fecha/Hora Registro',
      'Número Turno',
      'Estado',
      'Fecha Carga',
      'Razón Social Transporte',
      'CUIT Transporte',
      'Teléfono Transporte',
      'Email Transporte',
      'Razón Social Cliente',
      'Nombre Chofer',
      'DNI Chofer',
      'Teléfono Chofer',
      'Licencia Vigencia',
      'ART Empresa',
      'ART Vigencia',
      'Patente Camión',
      'Patente Semi',
      'VTV',
      'Seguro Empresa',
      'Seguro Vigencia',
      'Tipo Camión',
      'Capacidad Máxima (kg)',
      'Hora Llegada',
      'EPP Confirmado',
      'Normas Aceptadas',
      'ID Único'
    ];
    
    sheet.getRange(1, 1, 1, encabezados.length).setValues([encabezados]);
    
    // Aplicar formato a los encabezados
    const headerRange = sheet.getRange(1, 1, 1, encabezados.length);
    headerRange.setBackground('#4285f4');
    headerRange.setFontColor('#ffffff');
    headerRange.setFontWeight('bold');
    
    // Congelar la primera fila
    sheet.setFrozenRows(1);
    
    console.log('📋 Encabezados creados exitosamente para Piedra Grande');
    
  } catch (error) {
    console.error('❌ Error al crear encabezados:', error);
    throw error;
  }
}

/**
 * Prepara los datos para insertar en una fila
 */
function prepararDatosFila(data) {
  const ahora = new Date();
  
  return [
    ahora.toLocaleString('es-AR'), // Fecha/Hora Registro
    data.numeroTurno || '',
    data.estado || 'pendiente',
    data.fechaCarga || '',
    data.razonSocialTransporte || '',
    data.cuitTransporte || '',
    data.telefonoTransporte || '',
    data.mailTransporte || '',
    data.razonSocialCliente || '',
    data.nombreChofer || '',
    data.dniChofer || '',
    data.telefonoChofer || '',
    data.licenciaConducir || '',
    data.artEmpresa || '',
    data.artVigencia || '',
    data.patenteCamion || '',
    data.patenteSemi || '',
    data.vtv || '',
    data.seguroEmpresa || '',
    data.seguroVigencia || '',
    data.tipoCamion || '',
    data.capacidadMaxima || '',
    data.horaLlegada || '',
    data.epp ? 'Sí' : 'No',
    data.normas ? 'Sí' : 'No',
    data.id || ''
  ];
}

/**
 * Aplica formato condicional a la hoja
 */
function aplicarFormato(sheet) {
  try {
    const lastRow = sheet.getLastRow();
    if (lastRow <= 1) return;
    
    // Formato para la columna de estado (columna C)
    const estadoRange = sheet.getRange(2, 3, lastRow - 1, 1);
    
    // Limpiar reglas existentes
    sheet.clearConditionalFormatRules();
    
    // Reglas de formato condicional
    const rules = [];
    
    // Verde para aprobado
    rules.push(SpreadsheetApp.newConditionalFormatRule()
      .whenTextEqualTo('aprobado')
      .setBackground('#d4edda')
      .setFontColor('#155724')
      .setRanges([estadoRange])
      .build());
    
    // Amarillo para pendiente
    rules.push(SpreadsheetApp.newConditionalFormatRule()
      .whenTextEqualTo('pendiente')
      .setBackground('#fff3cd')
      .setFontColor('#856404')
      .setRanges([estadoRange])
      .build());
    
    // Rojo para rechazado
    rules.push(SpreadsheetApp.newConditionalFormatRule()
      .whenTextEqualTo('rechazado')
      .setBackground('#f8d7da')
      .setFontColor('#721c24')
      .setRanges([estadoRange])
      .build());
    
    sheet.setConditionalFormatRules(rules);
    
    // Auto-ajustar ancho de columnas
    sheet.autoResizeColumns(1, sheet.getLastColumn());
    
    console.log('🎨 Formato aplicado correctamente');
    
  } catch (error) {
    console.error('❌ Error al aplicar formato:', error);
    // No lanzar error, solo registrar
  }
}

/**
 * Crea una respuesta HTTP estándar
 */
function createResponse(data) {
  return ContentService
    .createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Función de prueba para verificar que todo funciona
 * EJECUTA ESTA FUNCIÓN MANUALMENTE PARA PROBAR
 */
function probarScript() {
  console.log('🧪 Iniciando prueba del script para Piedra Grande...');
  
  try {
    const config = getConfig();
    console.log('📊 Configuración cargada:', config);
    
    const datosPrueba = {
      numeroTurno: 'TEST-PG-' + Date.now(),
      estado: 'pendiente',
      fechaCarga: '2024-12-20',
      razonSocialTransporte: 'Transporte Piedra Grande Test S.A.',
      cuitTransporte: '20-12345678-9',
      telefonoTransporte: '+54 11 1234-5678',
      mailTransporte: 'test@piedragrande.com',
      razonSocialCliente: 'Cliente Piedra Grande Test',
      nombreChofer: 'Juan Pérez García',
      dniChofer: '12345678',
      telefonoChofer: '+54 11 8765-4321',
      licenciaConducir: '2025-12-31',
      artEmpresa: 'ART Piedra Grande',
      artVigencia: '2025-06-30',
      patenteCamion: 'PG123AB',
      patenteSemi: 'PG456CD',
      vtv: '2025-03-15',
      seguroEmpresa: 'Seguros Piedra Grande',
      seguroVigencia: '2025-08-20',
      tipoCamion: 'Volcadora',
      capacidadMaxima: '30000',
      horaLlegada: '08:30',
      epp: true,
      normas: true,
      id: 'test-pg-' + Date.now()
    };
    
    const resultado = procesarSolicitudTurno(datosPrueba);
    console.log('✅ Prueba exitosa para Piedra Grande:', resultado);
    
    return {
      pruebaGuardado: resultado,
      status: 'success',
      message: 'Prueba completada exitosamente para Sistema de Turnos Piedra Grande',
      config: config
    };
    
  } catch (error) {
    console.error('❌ Error en la prueba:', error);
    return { 
      status: 'error', 
      message: error.toString(),
      stack: error.stack
    };
  }
}

/**
 * Función simple para verificar la configuración
 */
function verificarConfiguracion() {
  try {
    const config = getConfig();
    console.log('📊 Configuración:', config);
    
    // Intentar abrir la hoja
    const spreadsheet = SpreadsheetApp.openById(config.SPREADSHEET_ID);
    console.log('✅ Hoja accesible:', spreadsheet.getName());
    
    return {
      status: 'success',
      message: 'Configuración verificada correctamente',
      config: config,
      sheetName: spreadsheet.getName(),
      sheetUrl: spreadsheet.getUrl()
    };
    
  } catch (error) {
    console.error('❌ Error al verificar configuración:', error);
    return {
      status: 'error',
      message: error.toString(),
      config: getConfig()
    };
  }
}

/**
 * Función para limpiar datos de prueba
 */
function limpiarDatosPrueba() {
  try {
    const sheet = abrirOCrearHoja();
    const data = sheet.getDataRange().getValues();
    
    if (data.length <= 1) {
      console.log('No hay datos para limpiar');
      return { status: 'success', message: 'No hay datos para limpiar' };
    }
    
    // Filtrar filas que no sean de prueba
    const headers = data[0];
    const rows = data.slice(1);
    const filasLimpias = rows.filter(row => {
      const numeroTurno = row[1]; // Columna B (Número Turno)
      return !numeroTurno.toString().startsWith('TEST-');
    });
    
    // Limpiar la hoja y volver a escribir
    sheet.clear();
    sheet.getRange(1, 1, 1, headers.length).setValues([headers]);
    
    if (filasLimpias.length > 0) {
      sheet.getRange(2, 1, filasLimpias.length, headers.length).setValues(filasLimpias);
    }
    
    // Reaplicar formato
    crearEncabezados(sheet);
    aplicarFormato(sheet);
    
    console.log(`🧹 Datos de prueba limpiados en Piedra Grande. Filas restantes: ${filasLimpias.length}`);
    return { 
      status: 'success', 
      message: `Limpieza completada. ${filasLimpias.length} registros reales conservados.` 
    };
    
  } catch (error) {
    console.error('❌ Error al limpiar datos:', error);
    return { status: 'error', message: error.toString() };
  }
}
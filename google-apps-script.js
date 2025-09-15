/**
 * Google Apps Script para Sistema de Turnos de Carga
 * Este script debe ser configurado en Google Apps Script (script.google.com)
 */

// Configuración - CAMBIAR ESTOS VALORES
const SPREADSHEET_ID = 'TU_SPREADSHEET_ID_AQUI'; // ID de tu Google Sheets
const SHEET_NAME = 'TurnosCarga'; // Nombre de la hoja

/**
 * Función principal que maneja las solicitudes POST
 */
function doPost(e) {
  try {
    console.log('📝 Recibiendo datos:', e.postData.contents);
    
    // Parsear los datos JSON
    const data = JSON.parse(e.postData.contents);
    
    // Si es un test, responder inmediatamente
    if (data.test) {
      console.log('🧪 Test de conexión recibido');
      return createResponse({ status: 'success', message: 'Test exitoso' });
    }
    
    // Procesar la solicitud de turno
    const result = procesarSolicitudTurno(data);
    
    return createResponse(result);
    
  } catch (error) {
    console.error('❌ Error en doPost:', error);
    return createResponse({ 
      status: 'error', 
      message: error.toString() 
    });
  }
}

/**
 * Función GET para pruebas
 */
function doGet(e) {
  return createResponse({ 
    status: 'success', 
    message: 'Google Apps Script funcionando correctamente',
    timestamp: new Date().toISOString()
  });
}

/**
 * Procesa una solicitud de turno y la guarda en Google Sheets
 */
function procesarSolicitudTurno(data) {
  try {
    console.log('🚛 Procesando solicitud de turno:', data.numeroTurno);
    
    // Abrir o crear la hoja de cálculo
    const sheet = abrirOCrearHoja();
    
    // Preparar los datos para insertar
    const fila = prepararDatosFila(data);
    
    // Insertar la fila
    sheet.appendRow(fila);
    
    // Aplicar formato si es necesario
    aplicarFormato(sheet);
    
    console.log('✅ Solicitud guardada exitosamente');
    
    return {
      status: 'success',
      message: 'Solicitud registrada correctamente',
      numeroTurno: data.numeroTurno,
      timestamp: new Date().toISOString()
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
    // Intentar abrir la hoja de cálculo existente
    let spreadsheet;
    if (SPREADSHEET_ID && SPREADSHEET_ID !== 'TU_SPREADSHEET_ID_AQUI') {
      spreadsheet = SpreadsheetApp.openById(SPREADSHEET_ID);
    } else {
      // Si no hay ID configurado, crear una nueva hoja
      spreadsheet = SpreadsheetApp.create('Sistema de Turnos de Carga');
      console.log('📊 Nueva hoja creada:', spreadsheet.getId());
      console.log('⚠️ Actualizar SPREADSHEET_ID en el script con:', spreadsheet.getId());
    }
    
    // Buscar la hoja por nombre o crearla
    let sheet = spreadsheet.getSheetByName(SHEET_NAME);
    
    if (!sheet) {
      sheet = spreadsheet.insertSheet(SHEET_NAME);
      console.log('📋 Nueva hoja creada:', SHEET_NAME);
      crearEncabezados(sheet);
    }
    
    // Verificar si necesita encabezados
    if (sheet.getLastRow() === 0) {
      crearEncabezados(sheet);
    }
    
    return sheet;
    
  } catch (error) {
    console.error('❌ Error al abrir/crear hoja:', error);
    throw error;
  }
}

/**
 * Crea los encabezados de la hoja
 */
function crearEncabezados(sheet) {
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
  
  console.log('📋 Encabezados creados');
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
 * Función para obtener todas las solicitudes (opcional)
 */
function obtenerSolicitudes() {
  try {
    const sheet = abrirOCrearHoja();
    const data = sheet.getDataRange().getValues();
    
    if (data.length <= 1) {
      return { status: 'success', data: [] };
    }
    
    const headers = data[0];
    const rows = data.slice(1);
    
    const solicitudes = rows.map(row => {
      const obj = {};
      headers.forEach((header, index) => {
        obj[header] = row[index];
      });
      return obj;
    });
    
    return { status: 'success', data: solicitudes };
    
  } catch (error) {
    console.error('❌ Error al obtener solicitudes:', error);
    return { status: 'error', message: error.toString() };
  }
}

/**
 * Función de prueba para verificar que todo funciona
 */
function probarScript() {
  console.log('🧪 Iniciando prueba del script...');
  
  const datosPrueba = {
    numeroTurno: 'TEST-001',
    estado: 'pendiente',
    fechaCarga: '2024-12-20',
    razonSocialTransporte: 'Transporte Test S.A.',
    cuitTransporte: '20-12345678-9',
    telefonoTransporte: '+54 11 1234-5678',
    mailTransporte: 'test@transporte.com',
    razonSocialCliente: 'Cliente Test',
    nombreChofer: 'Juan Pérez',
    dniChofer: '12345678',
    telefonoChofer: '+54 11 8765-4321',
    licenciaConducir: '2025-12-31',
    artEmpresa: 'ART Test',
    artVigencia: '2025-06-30',
    patenteCamion: 'ABC123',
    patenteSemi: 'DEF456',
    vtv: '2025-03-15',
    seguroEmpresa: 'Seguros Test',
    seguroVigencia: '2025-08-20',
    tipoCamion: 'Furgón',
    capacidadMaxima: '25000',
    horaLlegada: '14:30',
    epp: true,
    normas: true,
    id: 'test-' + Date.now()
  };
  
  try {
    const resultado = procesarSolicitudTurno(datosPrueba);
    console.log('✅ Prueba exitosa:', resultado);
    return resultado;
  } catch (error) {
    console.error('❌ Error en la prueba:', error);
    return { status: 'error', message: error.toString() };
  }
}
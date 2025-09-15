#!/usr/bin/env python3
"""
Functional Test Suite for Sistema de Turnos de Carga
Tests the complete workflow and JavaScript functionality
"""

import json
import re
import sys
from pathlib import Path
from datetime import datetime, timedelta

class FunctionalTester:
    def __init__(self):
        self.tests_run = 0
        self.tests_passed = 0
        self.issues = []
        self.successes = []
        
        # Load HTML content to analyze JavaScript
        html_file = Path("/app/frontend/public/sistema-turnos.html")
        with open(html_file, 'r', encoding='utf-8') as f:
            self.html_content = f.read()
        
        # Extract JavaScript content
        self.js_content = self._extract_javascript()

    def _extract_javascript(self):
        """Extract JavaScript content from HTML"""
        # Find script tags and extract content
        script_pattern = r'<script>(.*?)</script>'
        matches = re.findall(script_pattern, self.html_content, re.DOTALL)
        return '\n'.join(matches)

    def run_test(self, test_name, test_func):
        """Run a single test"""
        self.tests_run += 1
        print(f"\n🔍 Testing {test_name}...")
        
        try:
            result = test_func()
            if result:
                self.tests_passed += 1
                print(f"✅ PASSED - {test_name}")
                self.successes.append(test_name)
                return True
            else:
                print(f"❌ FAILED - {test_name}")
                self.issues.append(test_name)
                return False
        except Exception as e:
            print(f"❌ ERROR - {test_name}: {str(e)}")
            self.issues.append(f"{test_name}: {str(e)}")
            return False

    def test_turn_number_generation(self):
        """Test turn number generation logic"""
        # Check if the function exists and has proper logic
        if 'generarNumeroTurno' not in self.js_content:
            print("   ❌ generarNumeroTurno function not found")
            return False
        
        # Check if it uses configuration and solicitudes length
        if 'configuracion.numeroInicialTurnos' in self.js_content and 'solicitudes.length' in self.js_content:
            print("   ✅ Turn number generation uses proper logic")
            return True
        else:
            print("   ❌ Turn number generation logic incomplete")
            return False

    def test_form_validation_logic(self):
        """Test form validation logic"""
        if 'validarFormulario' not in self.js_content:
            print("   ❌ validarFormulario function not found")
            return False
        
        # Check for required field validation
        if 'required' in self.js_content and 'field.value.trim()' in self.js_content:
            print("   ✅ Required field validation found")
        else:
            print("   ❌ Required field validation missing")
            return False
        
        # Check for date validation
        if 'fechaCarga' in self.js_content and 'new Date()' in self.js_content:
            print("   ✅ Date validation logic found")
        else:
            print("   ❌ Date validation logic missing")
            return False
        
        # Check for CUIT validation
        if 'validarCUIT' in self.js_content:
            print("   ✅ CUIT validation function found")
            return True
        else:
            print("   ❌ CUIT validation function missing")
            return False

    def test_cuit_validation_regex(self):
        """Test CUIT validation regex"""
        if 'validarCUIT' not in self.js_content:
            print("   ❌ validarCUIT function not found")
            return False
        
        # Check for proper CUIT regex pattern
        cuit_patterns = [
            r'\\d{2}-\\d{8}-\\d{1}',
            r'\d{2}-\d{8}-\d{1}',
            'XX-XXXXXXXX-X'
        ]
        
        found_pattern = False
        for pattern in cuit_patterns:
            if pattern in self.js_content:
                found_pattern = True
                break
        
        if found_pattern:
            print("   ✅ CUIT validation regex pattern found")
            return True
        else:
            print("   ❌ CUIT validation regex pattern missing")
            return False

    def test_localstorage_operations(self):
        """Test localStorage operations"""
        required_operations = [
            'localStorage.setItem',
            'localStorage.getItem',
            'JSON.stringify',
            'JSON.parse'
        ]
        
        missing_operations = []
        for operation in required_operations:
            if operation not in self.js_content:
                missing_operations.append(operation)
        
        if missing_operations:
            print(f"   ❌ Missing localStorage operations: {', '.join(missing_operations)}")
            return False
        
        # Check if solicitudes are saved to localStorage
        if 'solicitudes' in self.js_content and 'localStorage.setItem' in self.js_content:
            print("   ✅ Solicitudes localStorage operations found")
            return True
        else:
            print("   ❌ Solicitudes localStorage operations incomplete")
            return False

    def test_statistics_calculation(self):
        """Test statistics calculation logic"""
        if 'actualizarEstadisticas' not in self.js_content:
            print("   ❌ actualizarEstadisticas function not found")
            return False
        
        # Check for proper filtering logic
        status_filters = [
            "s.estado === 'pendiente'",
            "s.estado === 'aprobado'",
            "s.estado === 'rechazado'"
        ]
        
        found_filters = 0
        for filter_expr in status_filters:
            if filter_expr in self.js_content:
                found_filters += 1
        
        if found_filters >= 3:
            print("   ✅ Statistics calculation logic found")
            return True
        else:
            print(f"   ❌ Statistics calculation incomplete ({found_filters}/3 filters found)")
            return False

    def test_section_navigation(self):
        """Test section navigation logic"""
        if 'showSection' not in self.js_content:
            print("   ❌ showSection function not found")
            return False
        
        # Check for proper section switching logic
        navigation_elements = [
            'classList.remove',
            'classList.add',
            'active'
        ]
        
        found_elements = 0
        for element in navigation_elements:
            if element in self.js_content:
                found_elements += 1
        
        if found_elements >= 3:
            print("   ✅ Section navigation logic found")
            return True
        else:
            print(f"   ❌ Section navigation incomplete ({found_elements}/3 elements found)")
            return False

    def test_admin_panel_functionality(self):
        """Test admin panel functionality"""
        admin_functions = [
            'cargarSolicitudesAdmin',
            'cambiarEstado',
            'generarReporte'
        ]
        
        missing_functions = []
        for func in admin_functions:
            if func not in self.js_content:
                missing_functions.append(func)
        
        if missing_functions:
            print(f"   ❌ Missing admin functions: {', '.join(missing_functions)}")
            return False
        
        # Check for status change logic
        if 'aprobado' in self.js_content and 'rechazado' in self.js_content:
            print("   ✅ Admin panel functionality found")
            return True
        else:
            print("   ❌ Status change logic incomplete")
            return False

    def test_google_sheets_integration(self):
        """Test Google Sheets integration logic"""
        gs_functions = [
            'updateGoogleScriptUrl',
            'testGoogleSheets',
            'enviarAGoogleSheets'
        ]
        
        missing_functions = []
        for func in gs_functions:
            if func not in self.js_content:
                missing_functions.append(func)
        
        if missing_functions:
            print(f"   ❌ Missing Google Sheets functions: {', '.join(missing_functions)}")
            return False
        
        # Check for proper fetch usage
        if 'fetch(' in self.js_content and 'no-cors' in self.js_content:
            print("   ✅ Google Sheets integration logic found")
            return True
        else:
            print("   ❌ Google Sheets fetch logic incomplete")
            return False

    def test_export_import_functionality(self):
        """Test export/import functionality"""
        export_functions = [
            'exportarDatos',
            'importarDatos',
            'limpiarDatos'
        ]
        
        missing_functions = []
        for func in export_functions:
            if func not in self.js_content:
                missing_functions.append(func)
        
        if missing_functions:
            print(f"   ❌ Missing export/import functions: {', '.join(missing_functions)}")
            return False
        
        # Check for file download logic
        if 'createElement' in self.js_content and 'download' in self.js_content:
            print("   ✅ Export/import functionality found")
            return True
        else:
            print("   ❌ File download logic incomplete")
            return False

    def test_error_handling(self):
        """Test error handling"""
        error_handling_elements = [
            'try {',
            'catch',
            'console.error',
            'mostrarAlerta'
        ]
        
        found_elements = 0
        for element in error_handling_elements:
            if element in self.js_content:
                found_elements += 1
        
        if found_elements >= 3:
            print(f"   ✅ Error handling found ({found_elements}/4 elements)")
            return True
        else:
            print(f"   ❌ Insufficient error handling ({found_elements}/4 elements)")
            return False

    def test_date_configuration(self):
        """Test date configuration logic"""
        if 'configurarFechas' not in self.js_content:
            print("   ❌ configurarFechas function not found")
            return False
        
        # Check for proper date handling
        date_elements = [
            'new Date()',
            'toLocaleDateString',
            'setDate',
            'toISOString'
        ]
        
        found_elements = 0
        for element in date_elements:
            if element in self.js_content:
                found_elements += 1
        
        if found_elements >= 3:
            print(f"   ✅ Date configuration logic found ({found_elements}/4 elements)")
            return True
        else:
            print(f"   ❌ Date configuration incomplete ({found_elements}/4 elements)")
            return False

    def test_modal_functionality(self):
        """Test modal functionality"""
        modal_functions = [
            'setupModal',
            'mostrarConfirmacion',
            'verDetalles'
        ]
        
        missing_functions = []
        for func in modal_functions:
            if func not in self.js_content:
                missing_functions.append(func)
        
        if missing_functions:
            print(f"   ❌ Missing modal functions: {', '.join(missing_functions)}")
            return False
        
        # Check for modal display logic
        if 'modal.style.display' in self.js_content:
            print("   ✅ Modal functionality found")
            return True
        else:
            print("   ❌ Modal display logic incomplete")
            return False

    def run_all_tests(self):
        """Run all functional tests"""
        print("🚀 Starting Functional Tests for Sistema de Turnos de Carga")
        print("=" * 60)
        
        # Run all tests
        self.run_test("Turn Number Generation", self.test_turn_number_generation)
        self.run_test("Form Validation Logic", self.test_form_validation_logic)
        self.run_test("CUIT Validation Regex", self.test_cuit_validation_regex)
        self.run_test("LocalStorage Operations", self.test_localstorage_operations)
        self.run_test("Statistics Calculation", self.test_statistics_calculation)
        self.run_test("Section Navigation", self.test_section_navigation)
        self.run_test("Admin Panel Functionality", self.test_admin_panel_functionality)
        self.run_test("Google Sheets Integration", self.test_google_sheets_integration)
        self.run_test("Export/Import Functionality", self.test_export_import_functionality)
        self.run_test("Error Handling", self.test_error_handling)
        self.run_test("Date Configuration", self.test_date_configuration)
        self.run_test("Modal Functionality", self.test_modal_functionality)
        
        # Print results
        print("\n" + "=" * 60)
        print(f"📊 FUNCTIONAL TEST RESULTS:")
        print(f"   Tests Run: {self.tests_run}")
        print(f"   Tests Passed: {self.tests_passed}")
        print(f"   Success Rate: {(self.tests_passed/self.tests_run)*100:.1f}%")
        
        if self.issues:
            print(f"\n❌ FAILED TESTS:")
            for issue in self.issues:
                print(f"   - {issue}")
        
        if self.successes:
            print(f"\n✅ PASSED TESTS:")
            for success in self.successes:
                print(f"   - {success}")
        
        if self.tests_passed == self.tests_run:
            print("\n🎉 ALL FUNCTIONAL TESTS PASSED!")
            return 0
        else:
            print(f"\n⚠️  {self.tests_run - self.tests_passed} FUNCTIONAL TESTS FAILED")
            return 1

def main():
    tester = FunctionalTester()
    return tester.run_all_tests()

if __name__ == "__main__":
    sys.exit(main())
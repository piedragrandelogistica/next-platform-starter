#!/usr/bin/env python3
"""
HTML Sistema de Turnos de Carga Test Suite
Tests the HTML system structure, JavaScript functionality, and validates requirements
"""

import re
import json
from pathlib import Path
from bs4 import BeautifulSoup
import sys

class HTMLSystemTester:
    def __init__(self, html_file_path="/app/frontend/public/sistema-turnos.html"):
        self.html_file_path = Path(html_file_path)
        self.tests_run = 0
        self.tests_passed = 0
        self.issues = []
        self.successes = []
        
        # Load HTML content
        try:
            with open(self.html_file_path, 'r', encoding='utf-8') as f:
                self.html_content = f.read()
            self.soup = BeautifulSoup(self.html_content, 'html.parser')
        except Exception as e:
            print(f"❌ Error loading HTML file: {e}")
            sys.exit(1)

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

    def test_basic_html_structure(self):
        """Test basic HTML structure"""
        # Check DOCTYPE
        if not self.html_content.startswith('<!DOCTYPE html>'):
            print("   ❌ Missing DOCTYPE declaration")
            return False
        
        # Check essential elements
        essential_elements = ['html', 'head', 'body', 'title']
        for element in essential_elements:
            if not self.soup.find(element):
                print(f"   ❌ Missing {element} element")
                return False
        
        # Check title
        title = self.soup.find('title')
        if title and 'Sistema de Turnos de Carga' in title.text:
            print("   ✅ Correct title found")
        else:
            print("   ❌ Incorrect or missing title")
            return False
        
        print("   ✅ Basic HTML structure is valid")
        return True

    def test_navigation_structure(self):
        """Test navigation buttons structure"""
        nav_buttons = self.soup.find_all(class_='nav-btn')
        
        if len(nav_buttons) != 4:
            print(f"   ❌ Expected 4 navigation buttons, found {len(nav_buttons)}")
            return False
        
        expected_buttons = ['Solicitar Turno', 'Administrar', 'Consultar Estado', 'Configuración']
        found_buttons = [btn.get_text().strip() for btn in nav_buttons]
        
        for expected in expected_buttons:
            if expected not in found_buttons:
                print(f"   ❌ Missing navigation button: {expected}")
                return False
        
        print(f"   ✅ All 4 navigation buttons found: {', '.join(found_buttons)}")
        return True

    def test_form_structure(self):
        """Test main form structure"""
        form = self.soup.find('form', id='turnoForm')
        if not form:
            print("   ❌ Main form #turnoForm not found")
            return False
        
        # Check required form fields
        required_fields = [
            'numeroTurno', 'fechaCarga', 'razonSocialTransporte', 'cuitTransporte',
            'telefonoTransporte', 'mailTransporte', 'razonSocialCliente',
            'nombreChofer', 'dniChofer', 'telefonoChofer', 'licenciaConducir',
            'artEmpresa', 'artVigencia', 'patenteCamion', 'vtv',
            'seguroEmpresa', 'seguroVigencia', 'tipoCamion', 'capacidadMaxima',
            'horaLlegada', 'epp', 'normas'
        ]
        
        missing_fields = []
        for field in required_fields:
            if not self.soup.find(attrs={'name': field}) and not self.soup.find(id=field):
                missing_fields.append(field)
        
        if missing_fields:
            print(f"   ❌ Missing form fields: {', '.join(missing_fields)}")
            return False
        
        print(f"   ✅ All {len(required_fields)} required form fields found")
        return True

    def test_form_validations(self):
        """Test form validation attributes"""
        # Check required fields
        required_inputs = self.soup.find_all(attrs={'required': True})
        if len(required_inputs) < 15:  # Should have many required fields
            print(f"   ❌ Expected at least 15 required fields, found {len(required_inputs)}")
            return False
        
        # Check CUIT pattern validation
        cuit_input = self.soup.find(id='cuitTransporte')
        if cuit_input and cuit_input.get('pattern'):
            pattern = cuit_input.get('pattern')
            # The pattern should match CUIT format XX-XXXXXXXX-X
            if 'd{2}' in pattern and 'd{8}' in pattern and 'd{1}' in pattern:
                print("   ✅ CUIT validation pattern found")
            else:
                print(f"   ❌ CUIT validation pattern incorrect: {pattern}")
                return False
        else:
            print("   ❌ CUIT validation pattern missing")
            return False
        
        # Check date inputs
        date_inputs = self.soup.find_all(attrs={'type': 'date'})
        if len(date_inputs) < 5:  # Should have multiple date fields
            print(f"   ❌ Expected at least 5 date inputs, found {len(date_inputs)}")
            return False
        
        print("   ✅ Form validations are properly configured")
        return True

    def test_sections_structure(self):
        """Test all main sections exist"""
        expected_sections = ['solicitar', 'administrar', 'consultar', 'configuracion']
        
        for section_id in expected_sections:
            section = self.soup.find(id=section_id)
            if not section:
                print(f"   ❌ Section #{section_id} not found")
                return False
            
            if 'section' not in section.get('class', []):
                print(f"   ❌ Section #{section_id} missing 'section' class")
                return False
        
        print(f"   ✅ All {len(expected_sections)} main sections found")
        return True

    def test_javascript_functions(self):
        """Test JavaScript functions exist"""
        # Extract JavaScript content
        script_tags = self.soup.find_all('script')
        js_content = ""
        for script in script_tags:
            if script.string:
                js_content += script.string
        
        # Check for essential functions
        essential_functions = [
            'showSection', 'generarNumeroTurno', 'procesarSolicitud',
            'validarFormulario', 'validarCUIT', 'cargarSolicitudes',
            'actualizarEstadisticas', 'consultarEstado', 'exportarDatos',
            'updateGoogleScriptUrl', 'testGoogleSheets'
        ]
        
        missing_functions = []
        for func in essential_functions:
            if f"function {func}" not in js_content and f"{func} =" not in js_content:
                missing_functions.append(func)
        
        if missing_functions:
            print(f"   ❌ Missing JavaScript functions: {', '.join(missing_functions)}")
            return False
        
        print(f"   ✅ All {len(essential_functions)} essential JavaScript functions found")
        return True

    def test_css_styling(self):
        """Test CSS styling exists"""
        style_tags = self.soup.find_all('style')
        if not style_tags:
            print("   ❌ No CSS styles found")
            return False
        
        css_content = ""
        for style in style_tags:
            if style.string:
                css_content += style.string
        
        # Check for essential CSS classes
        essential_classes = [
            '.nav-btn', '.form-section', '.btn', '.solicitud-card',
            '.modal', '.alert', '.stat-card', '.config-section'
        ]
        
        missing_classes = []
        for css_class in essential_classes:
            if css_class not in css_content:
                missing_classes.append(css_class)
        
        if missing_classes:
            print(f"   ❌ Missing CSS classes: {', '.join(missing_classes)}")
            return False
        
        print(f"   ✅ All {len(essential_classes)} essential CSS classes found")
        return True

    def test_responsive_design(self):
        """Test responsive design elements"""
        style_tags = self.soup.find_all('style')
        css_content = ""
        for style in style_tags:
            if style.string:
                css_content += style.string
        
        # Check for media queries
        if '@media' not in css_content:
            print("   ❌ No media queries found for responsive design")
            return False
        
        # Check for mobile breakpoint
        if 'max-width: 768px' not in css_content:
            print("   ❌ Mobile breakpoint not found")
            return False
        
        print("   ✅ Responsive design elements found")
        return True

    def test_accessibility_features(self):
        """Test accessibility features"""
        # Check for labels
        labels = self.soup.find_all('label')
        inputs = self.soup.find_all('input')
        
        if len(labels) < len(inputs) * 0.8:  # At least 80% of inputs should have labels
            print(f"   ❌ Insufficient labels: {len(labels)} labels for {len(inputs)} inputs")
            return False
        
        # Check for alt attributes on images (if any)
        images = self.soup.find_all('img')
        for img in images:
            if not img.get('alt'):
                print("   ❌ Image without alt attribute found")
                return False
        
        print("   ✅ Basic accessibility features present")
        return True

    def test_localstorage_usage(self):
        """Test localStorage usage in JavaScript"""
        script_tags = self.soup.find_all('script')
        js_content = ""
        for script in script_tags:
            if script.string:
                js_content += script.string
        
        # Check for localStorage operations
        localstorage_operations = ['localStorage.setItem', 'localStorage.getItem', 'localStorage.removeItem']
        
        found_operations = []
        for operation in localstorage_operations:
            if operation in js_content:
                found_operations.append(operation)
        
        if len(found_operations) < 2:
            print(f"   ❌ Insufficient localStorage operations found: {found_operations}")
            return False
        
        print(f"   ✅ localStorage operations found: {', '.join(found_operations)}")
        return True

    def run_all_tests(self):
        """Run all tests"""
        print("🚀 Starting HTML Sistema de Turnos de Carga Tests")
        print("=" * 60)
        
        # Run all tests
        self.run_test("Basic HTML Structure", self.test_basic_html_structure)
        self.run_test("Navigation Structure", self.test_navigation_structure)
        self.run_test("Form Structure", self.test_form_structure)
        self.run_test("Form Validations", self.test_form_validations)
        self.run_test("Sections Structure", self.test_sections_structure)
        self.run_test("JavaScript Functions", self.test_javascript_functions)
        self.run_test("CSS Styling", self.test_css_styling)
        self.run_test("Responsive Design", self.test_responsive_design)
        self.run_test("Accessibility Features", self.test_accessibility_features)
        self.run_test("LocalStorage Usage", self.test_localstorage_usage)
        
        # Print results
        print("\n" + "=" * 60)
        print(f"📊 HTML SYSTEM TEST RESULTS:")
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
            print("\n🎉 ALL HTML SYSTEM TESTS PASSED!")
            return 0
        else:
            print(f"\n⚠️  {self.tests_run - self.tests_passed} HTML SYSTEM TESTS FAILED")
            return 1

def main():
    tester = HTMLSystemTester()
    return tester.run_all_tests()

if __name__ == "__main__":
    sys.exit(main())
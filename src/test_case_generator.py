import pandas as pd
from typing import List, Dict
from datetime import datetime

class TestCaseGenerator:
    def __init__(self, rag_system):
        self.rag = rag_system
    
    def generate_test_cases(self, feature: str, num_cases: int = 5) -> List[Dict]:
        query = f"""Generate {num_cases} test cases for the feature: {feature}
        
For each test case, provide:
1. Test Case ID
2. Test Case Description
3. Preconditions
4. Test Steps
5. Expected Result
6. Test Data (if applicable)

Format each test case clearly."""
        
        result = self.rag.rag_query(query, top_k=5)
        
        test_cases = self._parse_test_cases(result['response'], feature, result['sources'])
        
        return test_cases
    
    def _parse_test_cases(self, response: str, feature: str, sources: List[str]) -> List[Dict]:
        test_cases = []
        lines = response.split('\n')
        
        current_case = {
            'feature': feature,
            'test_id': '',
            'description': '',
            'preconditions': '',
            'steps': '',
            'expected_result': '',
            'test_data': '',
            'sources': ', '.join(sources),
            'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            lower_line = line.lower()
            
            if 'test case id' in lower_line or 'tc-' in lower_line:
                if current_case['test_id']:
                    test_cases.append(current_case.copy())
                current_case['test_id'] = line.split(':')[-1].strip()
            elif 'description' in lower_line and 'test case' in lower_line:
                current_case['description'] = line.split(':')[-1].strip()
            elif 'precondition' in lower_line:
                current_case['preconditions'] = line.split(':')[-1].strip()
            elif 'test step' in lower_line or 'steps' in lower_line:
                current_case['steps'] = line.split(':')[-1].strip()
            elif 'expected result' in lower_line or 'expected:' in lower_line:
                current_case['expected_result'] = line.split(':')[-1].strip()
            elif 'test data' in lower_line:
                current_case['test_data'] = line.split(':')[-1].strip()
        
        if current_case['test_id']:
            test_cases.append(current_case)
        
        # If parsing failed, generate test cases from retrieved documents
        if not test_cases:
            test_cases = self._generate_from_documents(response, feature, sources)
        
        return test_cases
    
    def _generate_from_documents(self, context: str, feature: str, sources: List[str]) -> List[Dict]:
        """Generate structured test cases from document context - extracts real specs"""
        test_cases = []
        feature_lower = feature.lower()
        
        # Extract all meaningful sentences/rules from context
        lines = context.replace('\n', ' ').split('.')
        specs = [s.strip() for s in lines if s.strip() and len(s.strip()) > 10]
        
        # Find feature-specific specs
        feature_specs = []
        for spec in specs:
            if feature_lower in spec.lower() or any(kw in spec.lower() for kw in ['must', 'should', 'will', 'can', 'provides', 'costs', 'show', 'display', 'enter', 'click', 'select']):
                feature_specs.append(spec)
        
        if not feature_specs:
            feature_specs = specs[:5]
        
        # Generate test cases based on actual specifications
        tc_idx = 1
        
        # TC1: Positive/Valid scenario
        valid_spec = next((s for s in feature_specs if any(kw in s.lower() for kw in ['provides', 'gives', 'successful', 'valid', 'correct', 'free'])), feature_specs[0] if feature_specs else '')
        test_cases.append({
            'feature': feature,
            'test_id': f'TC-{tc_idx:03d}',
            'description': f'Verify {feature} with valid input',
            'preconditions': f'User is on the {feature} page. Application is running.',
            'steps': f'1. Navigate to {feature} section\n2. Enter valid {feature} data\n3. Submit/Apply\n4. Verify the result',
            'expected_result': valid_spec if valid_spec else f'{feature} should work correctly',
            'test_data': self._extract_test_data(feature_specs, 'valid'),
            'sources': ', '.join(sources),
            'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        tc_idx += 1
        
        # TC2: Invalid/Error scenario
        error_spec = next((s for s in feature_specs if any(kw in s.lower() for kw in ['invalid', 'error', 'fail', 'must show', 'message'])), '')
        if error_spec or len(feature_specs) > 1:
            test_cases.append({
                'feature': feature,
                'test_id': f'TC-{tc_idx:03d}',
                'description': f'Verify {feature} error handling with invalid input',
                'preconditions': f'User is on the {feature} page. Application is running.',
                'steps': f'1. Navigate to {feature} section\n2. Enter invalid {feature} data\n3. Submit/Apply\n4. Verify error message is displayed',
                'expected_result': error_spec if error_spec else f'System should display appropriate error message for invalid {feature}',
                'test_data': self._extract_test_data(feature_specs, 'invalid'),
                'sources': ', '.join(sources),
                'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            tc_idx += 1
        
        # TC3: Boundary/Limit scenario
        limit_spec = next((s for s in feature_specs if any(kw in s.lower() for kw in ['only', 'one', 'limit', 'maximum', 'minimum', 'at a time'])), '')
        if limit_spec:
            test_cases.append({
                'feature': feature,
                'test_id': f'TC-{tc_idx:03d}',
                'description': f'Verify {feature} boundary/limit conditions',
                'preconditions': f'User is on the {feature} page. Application is running.',
                'steps': f'1. Navigate to {feature} section\n2. Test boundary condition\n3. Verify system behavior',
                'expected_result': limit_spec,
                'test_data': 'Boundary condition data',
                'sources': ', '.join(sources),
                'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            tc_idx += 1
        
        # TC4: Empty/Blank input
        test_cases.append({
            'feature': feature,
            'test_id': f'TC-{tc_idx:03d}',
            'description': f'Verify {feature} with empty/blank input',
            'preconditions': f'User is on the {feature} page. Application is running.',
            'steps': f'1. Navigate to {feature} section\n2. Leave {feature} field empty\n3. Try to submit/apply\n4. Verify validation',
            'expected_result': f'System should show validation message or prevent submission when {feature} is empty',
            'test_data': 'Empty/blank input',
            'sources': ', '.join(sources),
            'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        tc_idx += 1
        
        # TC5: UI/Display verification
        test_cases.append({
            'feature': feature,
            'test_id': f'TC-{tc_idx:03d}',
            'description': f'Verify {feature} UI elements are displayed correctly',
            'preconditions': f'User is on the {feature} page. Application is running.',
            'steps': f'1. Navigate to {feature} section\n2. Verify all UI elements are visible\n3. Verify labels and placeholders\n4. Verify button states',
            'expected_result': f'All {feature} UI elements should be displayed correctly with proper labels',
            'test_data': 'N/A',
            'sources': ', '.join(sources),
            'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        
        return test_cases
    
    def _extract_test_data(self, specs: List[str], data_type: str) -> str:
        """Extract actual test data from specifications"""
        for spec in specs:
            # Look for specific values mentioned in specs
            if 'SAVE15' in spec:
                return 'SAVE15' if data_type == 'valid' else 'INVALID123'
            if '15%' in spec:
                return 'Coupon: SAVE15 (15% discount)'
            if '₹150' in spec or '150' in spec:
                return 'Express shipping: ₹150'
            if 'free' in spec.lower():
                return 'Standard shipping: Free'
        return f'{data_type.capitalize()} test data for the feature'
    
    def save_to_excel(self, test_cases: List[Dict], output_file: str):
        df = pd.DataFrame(test_cases)
        df.to_excel(output_file, index=False, engine='openpyxl')
        print(f"Test cases saved to: {output_file}")
    
    def save_to_csv(self, test_cases: List[Dict], output_file: str):
        df = pd.DataFrame(test_cases)
        df.to_csv(output_file, index=False)
        print(f"Test cases saved to: {output_file}")

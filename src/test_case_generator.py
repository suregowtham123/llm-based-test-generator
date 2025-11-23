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
        
        if not test_cases:
            test_cases.append({
                'feature': feature,
                'test_id': 'TC-001',
                'description': 'Extracted from RAG response',
                'preconditions': 'See sources',
                'steps': response[:200],
                'expected_result': 'Based on retrieved documents',
                'test_data': 'N/A',
                'sources': ', '.join(sources),
                'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return test_cases
    
    def save_to_excel(self, test_cases: List[Dict], output_file: str):
        df = pd.DataFrame(test_cases)
        df.to_excel(output_file, index=False, engine='openpyxl')
        print(f"Test cases saved to: {output_file}")
    
    def save_to_csv(self, test_cases: List[Dict], output_file: str):
        df = pd.DataFrame(test_cases)
        df.to_csv(output_file, index=False)
        print(f"Test cases saved to: {output_file}")

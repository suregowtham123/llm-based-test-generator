from typing import Dict, List
from datetime import datetime

class SeleniumScriptGenerator:
    def __init__(self, rag_system):
        self.rag = rag_system
    
    def generate_selenium_script(self, test_scenario: str, url: str = None) -> Dict[str, str]:
        query = f"""Generate a Selenium WebDriver script in Python for: {test_scenario}

Based on the HTML structure in the documents, provide:
1. Complete Selenium script with proper imports
2. Element locators (ID, CSS, XPath) from the actual HTML
3. Wait conditions
4. Assertions
5. Error handling

Use only elements that exist in the provided HTML documents."""
        
        result = self.rag.rag_query(query, top_k=5)
        
        script = self._format_selenium_script(
            result['response'], 
            test_scenario, 
            url, 
            result['sources']
        )
        
        return {
            'script': script,
            'sources': ', '.join(result['sources']),
            'scenario': test_scenario
        }
    
    def _format_selenium_script(self, response: str, scenario: str, url: str, sources: List[str]) -> str:
        if 'from selenium' not in response:
            script = f"""# Selenium Test Script
# Scenario: {scenario}
# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
# Sources: {', '.join(sources)}

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def test_{scenario.replace(' ', '_').lower()}():
    driver = webdriver.Chrome()
    
    try:
        # Navigate to application
        {"driver.get('" + url + "')" if url else "# driver.get('YOUR_URL_HERE')"}
        
        # Wait for page load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        
        # Generated test steps based on RAG retrieval:
        {response}
        
        print("Test passed successfully")
        
    except TimeoutException as e:
        print(f"Timeout error: {{e}}")
        raise
    except Exception as e:
        print(f"Test failed: {{e}}")
        raise
    finally:
        driver.quit()

if __name__ == "__main__":
    test_{scenario.replace(' ', '_').lower()}()
"""
        else:
            script = response
        
        return script
    
    def save_script(self, script_data: Dict[str, str], output_file: str):
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(script_data['script'])
        print(f"Selenium script saved to: {output_file}")

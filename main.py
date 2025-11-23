import os
import sys
from datetime import datetime

from config.config import Config
from src.document_processor import DocumentProcessor
from src.rag_system import RAGSystem
from src.test_case_generator import TestCaseGenerator
from src.selenium_generator import SeleniumScriptGenerator

def setup_environment():
    print("=" * 60)
    print("RAG-based QA Automation System")
    print("=" * 60)
    
    try:
        Config.validate()
        print("✓ Configuration validated")
    except ValueError as e:
        print(f"✗ Configuration error: {e}")
        print("\nPlease follow these steps:")
        print("1. Go to https://huggingface.co/settings/tokens")
        print("2. Click 'New token'")
        print("3. Give it a name (e.g., 'qa-automation')")
        print("4. Select 'Read' access")
        print("5. Copy the token")
        print("6. Create a .env file and add: HUGGINGFACE_TOKEN=your_token_here")
        sys.exit(1)
    
    os.makedirs(Config.DOCUMENTS_DIR, exist_ok=True)
    os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
    
    return True

def load_and_process_documents(doc_processor: DocumentProcessor, rag_system: RAGSystem):
    if rag_system.load_vector_db():
        print("✓ Loaded existing vector database")
        return True
    
    print("\nLoading documents from 'documents/' folder...")
    documents = doc_processor.load_all_documents()
    
    if not documents:
        print("\n⚠ No documents found in 'documents/' folder")
        print("Please add your project documents (HTML, PDF, TXT, DOCX) to the 'documents/' folder")
        return False
    
    print(f"✓ Loaded {len(documents)} documents")
    
    print("\nChunking documents...")
    chunks = doc_processor.chunk_documents(
        documents, 
        chunk_size=Config.CHUNK_SIZE,
        overlap=Config.CHUNK_OVERLAP
    )
    print(f"✓ Created {len(chunks)} chunks")
    
    print("\nBuilding vector database (this may take a few minutes)...")
    rag_system.build_vector_db(chunks)
    print("✓ Vector database created successfully")
    
    return True

def main_menu():
    print("\n" + "=" * 60)
    print("MAIN MENU")
    print("=" * 60)
    print("1. Generate Test Cases")
    print("2. Generate Selenium Script")
    print("3. Ask Question about Documents")
    print("4. Rebuild Vector Database")
    print("5. Exit")
    print("=" * 60)
    
    choice = input("Enter your choice (1-5): ").strip()
    return choice

def generate_test_cases(test_gen: TestCaseGenerator):
    print("\n" + "-" * 60)
    print("TEST CASE GENERATION")
    print("-" * 60)
    
    feature = input("Enter feature name (e.g., 'User Login', 'Discount Code'): ").strip()
    if not feature:
        print("Feature name cannot be empty")
        return
    
    num_cases = input("Number of test cases to generate (default: 5): ").strip()
    num_cases = int(num_cases) if num_cases.isdigit() else 5
    
    print(f"\nGenerating {num_cases} test cases for '{feature}'...")
    test_cases = test_gen.generate_test_cases(feature, num_cases)
    
    print(f"\n✓ Generated {len(test_cases)} test cases")
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    excel_file = f"output/test_cases_{feature.replace(' ', '_')}_{timestamp}.xlsx"
    csv_file = f"output/test_cases_{feature.replace(' ', '_')}_{timestamp}.csv"
    
    test_gen.save_to_excel(test_cases, excel_file)
    test_gen.save_to_csv(test_cases, csv_file)
    
    print("\nTest Case Preview:")
    for i, tc in enumerate(test_cases[:2], 1):
        print(f"\nTest Case {i}:")
        print(f"  ID: {tc.get('test_id', 'N/A')}")
        print(f"  Description: {tc.get('description', 'N/A')[:100]}...")
        print(f"  Sources: {tc.get('sources', 'N/A')}")

def generate_selenium(sel_gen: SeleniumScriptGenerator):
    print("\n" + "-" * 60)
    print("SELENIUM SCRIPT GENERATION")
    print("-" * 60)
    
    scenario = input("Enter test scenario (e.g., 'Login Test', 'Add to Cart'): ").strip()
    if not scenario:
        print("Scenario cannot be empty")
        return
    
    url = input("Enter application URL (optional, press Enter to skip): ").strip()
    
    print(f"\nGenerating Selenium script for '{scenario}'...")
    script_data = sel_gen.generate_selenium_script(scenario, url if url else None)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    script_file = f"output/test_{scenario.replace(' ', '_').lower()}_{timestamp}.py"
    
    sel_gen.save_script(script_data, script_file)
    
    print("\n✓ Selenium script generated successfully")
    print(f"Sources used: {script_data['sources']}")
    print(f"\nYou can run the script with: python {script_file}")

def ask_question(rag_system: RAGSystem):
    print("\n" + "-" * 60)
    print("ASK QUESTION ABOUT DOCUMENTS")
    print("-" * 60)
    
    question = input("Enter your question: ").strip()
    if not question:
        print("Question cannot be empty")
        return
    
    print("\nSearching documents...")
    result = rag_system.rag_query(question, top_k=Config.TOP_K_RESULTS)
    
    print("\n" + "=" * 60)
    print("ANSWER:")
    print("=" * 60)
    print(result['response'])
    
    print("\n" + "-" * 60)
    print(f"Sources: {', '.join(result['sources'])}")
    print("-" * 60)

def rebuild_database(doc_processor: DocumentProcessor, rag_system: RAGSystem):
    print("\n⚠ This will rebuild the entire vector database")
    confirm = input("Are you sure? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        print("\nRebuilding vector database...")
        documents = doc_processor.load_all_documents()
        
        if not documents:
            print("No documents found")
            return
        
        chunks = doc_processor.chunk_documents(
            documents,
            chunk_size=Config.CHUNK_SIZE,
            overlap=Config.CHUNK_OVERLAP
        )
        rag_system.build_vector_db(chunks)
        print("✓ Vector database rebuilt successfully")

def main():
    if not setup_environment():
        return
    
    print("\nInitializing RAG system...")
    doc_processor = DocumentProcessor(Config.DOCUMENTS_DIR)
    rag_system = RAGSystem(
        Config.EMBEDDING_MODEL,
        Config.LLM_MODEL,
        Config.HUGGINGFACE_TOKEN
    )
    
    if not load_and_process_documents(doc_processor, rag_system):
        print("\nPlease add documents and restart the application")
        return
    
    test_gen = TestCaseGenerator(rag_system)
    sel_gen = SeleniumScriptGenerator(rag_system)
    
    print("\n✓ System ready!")
    
    while True:
        choice = main_menu()
        
        if choice == '1':
            generate_test_cases(test_gen)
        elif choice == '2':
            generate_selenium(sel_gen)
        elif choice == '3':
            ask_question(rag_system)
        elif choice == '4':
            rebuild_database(doc_processor, rag_system)
        elif choice == '5':
            print("\nThank you for using RAG QA Automation System!")
            break
        else:
            print("\n⚠ Invalid choice. Please enter 1-5")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user")
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()

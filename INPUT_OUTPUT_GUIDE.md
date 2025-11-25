# 📥📤 INPUT & OUTPUT GUIDE

## Complete Guide: What Goes In and What Comes Out

---

## 🎯 OVERVIEW

```
INPUT (Your Documents) → RAG System → OUTPUT (Test Cases & Scripts)
```

---

## 📥 INPUTS: What You Provide

### 1. **Project Documents** (Required)

Place these in the `documents/` folder:

#### ✅ Supported File Types:

| File Type | Extension | What to Include |
|-----------|-----------|-----------------|
| **HTML Files** | `.html`, `.htm` | Web pages, UI screens, forms |
| **PDF Files** | `.pdf` | Specifications, requirements docs |
| **Text Files** | `.txt`, `.md` | Feature descriptions, test scenarios |
| **Word Documents** | `.docx` | Business requirements, user stories |

#### 📋 Example Input Documents:

**1. Specification Document (spec.txt or spec.pdf)**
```
Login Feature Specification

Username Field:
- ID: username
- Type: text input
- Required: Yes
- Max length: 50 characters
- Validation: Alphanumeric only

Password Field:
- ID: password
- Type: password input
- Required: Yes
- Min length: 8 characters

Login Button:
- ID: loginBtn
- Type: button
- Action: Submit form

Test Scenarios:
1. Valid login with correct credentials
2. Invalid username error handling
3. Empty field validation
4. SQL injection prevention
```

**2. HTML Page (login.html)**
```html
<!DOCTYPE html>
<html>
<body>
    <form id="loginForm">
        <input type="text" id="username" name="username" 
               placeholder="Username" required>
        
        <input type="password" id="password" name="password" 
               placeholder="Password" required>
        
        <button type="submit" id="loginBtn">Login</button>
        
        <div id="errorMsg" style="display:none;"></div>
    </form>
</body>
</html>
```

**3. API Documentation (api_docs.txt)**
```
POST /api/auth/login

Request:
{
  "username": "string",
  "password": "string"
}

Response Success (200):
{
  "success": true,
  "token": "jwt_token_here",
  "message": "Login successful"
}

Response Error (401):
{
  "success": false,
  "message": "Invalid credentials"
}
```

---

### 2. **User Queries** (What You Ask)

After uploading documents, you provide:

#### A. For Test Case Generation:
```
Input: Feature name
Examples:
  - "User Login"
  - "Password Reset"
  - "Shopping Cart Checkout"
  - "Discount Code Validation"
  - "User Registration"
```

#### B. For Selenium Script Generation:
```
Input: Test scenario + URL (optional)
Examples:
  - Scenario: "Login Test", URL: "https://example.com/login"
  - Scenario: "Add to Cart Test"
  - Scenario: "Checkout Process"
  - Scenario: "Form Validation Test"
```

#### C. For Q&A:
```
Input: Natural language question
Examples:
  - "What is the username field ID?"
  - "What are the validation rules for password?"
  - "List all API endpoints"
  - "What error messages should be shown?"
  - "What are the test scenarios for login?"
```

---

## 📤 OUTPUTS: What You Get

### 1. **Test Cases** (From Feature Name)

#### Input Example:
```
Feature: "User Login"
Number of test cases: 5
```

#### Output Format: Excel/CSV

| Column | Example Value |
|--------|---------------|
| **Test ID** | TC-LOGIN-001 |
| **Feature** | User Login |
| **Description** | Verify user can login with valid credentials |
| **Preconditions** | User account exists in system |
| **Test Steps** | 1. Navigate to login page<br>2. Enter username: "testuser"<br>3. Enter password: "Test@123"<br>4. Click Login button |
| **Expected Result** | User is redirected to dashboard<br>Success message displayed<br>Session token generated |
| **Test Data** | username: testuser<br>password: Test@123 |
| **Sources** | sample_login_spec.txt |
| **Generated Date** | 2024-11-23 10:30:00 |

#### Sample Excel Output:

```
File: test_cases_User_Login_20241123_103000.xlsx

Test Case 1:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Test ID: TC-LOGIN-001
Feature: User Login
Description: Valid login with correct credentials
Preconditions: User account exists
Steps:
  1. Open login page
  2. Enter username "testuser"
  3. Enter password "Test@123"
  4. Click Login button
Expected: User redirected to dashboard
Test Data: username=testuser, password=Test@123
Sources: sample_login_spec.txt

Test Case 2:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Test ID: TC-LOGIN-002
Feature: User Login
Description: Invalid username error handling
Preconditions: None
Steps:
  1. Open login page
  2. Enter invalid username "wronguser"
  3. Enter any password
  4. Click Login button
Expected: Error message "Invalid credentials" displayed
Test Data: username=wronguser
Sources: sample_login_spec.txt

Test Case 3:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Test ID: TC-LOGIN-003
Feature: User Login
Description: Empty username validation
Preconditions: None
Steps:
  1. Open login page
  2. Leave username field empty
  3. Enter password
  4. Click Login button
Expected: Error message "Username is required"
Test Data: username=empty
Sources: sample_login_spec.txt

... (more test cases)
```

---

### 2. **Selenium Scripts** (From Test Scenario)

#### Input Example:
```
Scenario: "Login Test"
URL: "https://example.com/login"
```

#### Output Format: Python Script

```python
# File: test_login_test_20241123_103500.py

# Selenium Test Script
# Scenario: Login Test
# Generated: 2024-11-23 10:35:00
# Sources: sample_login_page.html, sample_login_spec.txt

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def test_login_test():
    """
    Test Case: Login Test
    Validates user login functionality
    """
    
    driver = webdriver.Chrome()
    
    try:
        # Navigate to application
        driver.get('https://example.com/login')
        
        # Wait for page load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        
        # Step 1: Locate username field
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        
        # Step 2: Enter username
        username_field.clear()
        username_field.send_keys("testuser")
        
        # Step 3: Locate password field
        password_field = driver.find_element(By.ID, "password")
        
        # Step 4: Enter password
        password_field.clear()
        password_field.send_keys("Test@123")
        
        # Step 5: Click login button
        login_button = driver.find_element(By.ID, "loginBtn")
        login_button.click()
        
        # Step 6: Wait for navigation/response
        time.sleep(2)
        
        # Step 7: Verify successful login
        # Check if redirected or success message appears
        try:
            # Wait for dashboard or success indicator
            WebDriverWait(driver, 10).until(
                EC.url_contains("dashboard")
            )
            print("✅ Test passed: Login successful")
        except TimeoutException:
            print("❌ Test failed: Login did not complete")
            raise
        
        # Additional assertions based on requirements
        assert "error" not in driver.page_source.lower(), \
            "Error message found on page"
        
        print("✅ All assertions passed")
        
    except TimeoutException as e:
        print(f"⏱️ Timeout error: {e}")
        driver.save_screenshot("login_test_timeout.png")
        raise
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        driver.save_screenshot("login_test_error.png")
        raise
        
    finally:
        # Cleanup
        driver.quit()

if __name__ == "__main__":
    test_login_test()
    print("Test execution completed")
```

**Script Features:**
- ✅ Uses actual element IDs from your HTML
- ✅ Includes wait conditions
- ✅ Has error handling
- ✅ Takes screenshots on failure
- ✅ Ready to run immediately
- ✅ Shows source documents used

---

### 3. **Q&A Responses** (From Questions)

#### Input Example:
```
Question: "What is the username field ID and validation rules?"
```

#### Output Example:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ANSWER:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The username field has the following properties:

Element ID: "username"
Type: text input
Required: Yes
Maximum length: 50 characters
Validation rules:
  - Must be alphanumeric only
  - Minimum 3 characters
  - No special characters allowed
  - Case-sensitive

Example valid usernames:
  - testuser
  - user123
  - JohnDoe

Example invalid usernames:
  - ab (too short)
  - user@name (special character)
  - user name (space not allowed)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SOURCES:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

• sample_login_spec.txt
• sample_login_page.html

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🔄 COMPLETE WORKFLOW EXAMPLE

### Step-by-Step: From Documents to Outputs

#### **Step 1: Add Your Documents**

```bash
documents/
├── login_spec.txt          # Feature specifications
├── login_page.html         # UI HTML
├── api_docs.txt            # API documentation
└── test_scenarios.txt      # Test scenarios
```

#### **Step 2: Build Knowledge Base**

In the app:
1. Click "Build/Rebuild Knowledge Base"
2. Wait 30-60 seconds
3. See: "✅ Processed 4 documents into 156 chunks"

#### **Step 3A: Generate Test Cases**

**Input:**
```
Feature: Login Feature
Number: 10 test cases
```

**Output:** Excel file with 10 test cases
- File: `test_cases_Login_Feature_20241123.xlsx`
- Contains: Test IDs, steps, expected results, test data
- Sources: Shows which docs were used

#### **Step 3B: Generate Selenium Script**

**Input:**
```
Scenario: Complete Login Flow Test
URL: https://myapp.com/login
```

**Output:** Python script
- File: `test_complete_login_flow_20241123.py`
- Contains: Complete Selenium code
- Ready to run: `python test_complete_login_flow_20241123.py`

#### **Step 3C: Ask Questions**

**Input:**
```
"List all API endpoints and their request/response formats"
```

**Output:**
```
The API endpoints documented are:

1. POST /api/auth/login
   Request: {"username": "string", "password": "string"}
   Response: {"success": boolean, "token": "string"}

2. GET /api/user/profile
   Request: Headers - Authorization: Bearer <token>
   Response: {"user": {...}}

... (more endpoints)

Sources: api_docs.txt
```

---

## 📊 OUTPUT FILE NAMING

All outputs are saved to the `output/` folder:

```
output/
├── test_cases_Login_Feature_20241123_103000.xlsx
├── test_cases_Login_Feature_20241123_103000.csv
├── test_login_test_20241123_103500.py
├── test_checkout_flow_20241123_104500.py
└── ...
```

**Format:** `{type}_{feature}_{timestamp}.{extension}`

---

## 🎯 REAL-WORLD EXAMPLE

### Input Documents:

**1. shopping_cart.html**
```html
<div id="cart">
  <button id="addToCart" onclick="addItem()">Add to Cart</button>
  <div id="cartItems"></div>
  <button id="checkout">Checkout</button>
  <span id="totalPrice">$0.00</span>
</div>
```

**2. shopping_cart_spec.txt**
```
Shopping Cart Feature:
- Users can add items to cart
- Cart displays total price
- Checkout button navigates to payment
- Items can be removed
- Quantity can be updated
```

### Generated Test Cases:

```
TC-CART-001: Add Single Item to Cart
  Steps:
    1. Click product
    2. Click "Add to Cart" button
    3. Verify item appears in cart
    4. Verify price updates
  Expected: Item added, price = item price
  
TC-CART-002: Add Multiple Items
  Steps:
    1. Add item A
    2. Add item B
    3. Verify both items in cart
    4. Verify total = price A + price B
  Expected: Both items visible, correct total

TC-CART-003: Empty Cart Validation
  Steps:
    1. Open cart with 0 items
    2. Click Checkout
  Expected: Error "Cart is empty"
  
... (more test cases)
```

### Generated Selenium Script:

```python
def test_add_to_cart():
    driver.get("https://shop.example.com")
    
    # Find and click Add to Cart button
    add_btn = driver.find_element(By.ID, "addToCart")
    add_btn.click()
    
    # Wait for cart to update
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "cartItems"))
    )
    
    # Verify item added
    cart_items = driver.find_element(By.ID, "cartItems")
    assert len(cart_items.find_elements(By.CLASS_NAME, "item")) > 0
    
    # Verify price updated
    total = driver.find_element(By.ID, "totalPrice")
    assert total.text != "$0.00"
    
    print("✅ Test passed")
```

---

## ✨ KEY FEATURES OF OUTPUTS

### 1. **Grounded in Your Documents**
- ✅ Uses ONLY information from your files
- ✅ No hallucinated features
- ✅ Shows source documents

### 2. **Complete and Ready to Use**
- ✅ Test cases have all required fields
- ✅ Selenium scripts are runnable
- ✅ Proper error handling included

### 3. **Traceable**
- ✅ Every output shows which documents were used
- ✅ Can verify against original specs
- ✅ Timestamps for version control

### 4. **Professional Quality**
- ✅ Follows testing standards
- ✅ Includes assertions and validations
- ✅ Proper structure and formatting

---

## 🎊 Summary

**INPUT:** Your project documents (HTML, specs, APIs)  
**PROCESS:** RAG system finds relevant info  
**OUTPUT:** Test cases (Excel/CSV) + Selenium scripts (Python) + Answers

**No hallucination - everything based on YOUR documents!**

---

**Ready to try it? Upload your documents and start generating!** 🚀

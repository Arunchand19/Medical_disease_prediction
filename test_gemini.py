# -*- coding: utf-8 -*-
# Test script to verify Gemini API installation and functionality

try:
    import google.generativeai as genai
    print("SUCCESS: google.generativeai imported")
    
    # Test API configuration
    genai.configure(api_key="AIzaSyCAouaJf84ICtuwP8qwQGWLI_YCa2OTogA")
    print("SUCCESS: API key configured")
    
    # Test model creation
    model = genai.GenerativeModel('gemini-1.5-flash')
    print("SUCCESS: Model created")
    
    # Test simple generation
    response = model.generate_content("Hello, how are you?")
    print("SUCCESS: Response generated")
    print(f"Response: {response.text}")
    
except ImportError as e:
    print(f"ERROR: Import error: {e}")
    print("Try: pip install google-generativeai")
    
except Exception as e:
    print(f"ERROR: {e}")
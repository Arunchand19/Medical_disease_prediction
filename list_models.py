import google.generativeai as genai

genai.configure(api_key="AIzaSyCAouaJf84ICtuwP8qwQGWLI_YCa2OTogA")

print("Available models:")
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f"- {model.name}")
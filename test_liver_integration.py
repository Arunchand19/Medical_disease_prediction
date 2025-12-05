from simple_liver_disease_predictor import predict_liver_disease

# Test liver disease prediction with sample data
test_params = {
    'Age': 30,
    'Gender': 1,
    'Total_Bilirubin': 4.5,
    'Direct_Bilirubin': 2.9,
    'Alkaline_Phosphotase': 2000,
    'Alamine_Aminotransferase': 1005,
    'Aspartate_Aminotransferase': 2469,
    'Total_Protiens': 6.15,
    'Albumin': 3.2,
    'Albumin_and_Globulin_Ratio': 1.55
}

print("Testing Liver Disease Prediction Integration...")
result = predict_liver_disease(test_params)
print(f"Prediction: {result[0]} ({'Liver Patient' if result[0] == 1 else 'Non Liver Patient'})")
print(f"Confidence: {result[1]:.1%}")
print("Integration successful!")
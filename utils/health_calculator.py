import numpy as np

class HealthCalculator:
    def __init__(self):
        self.disease_weights = {
            'diabetes': 0.25,
            'heart': 0.25,
            'kidney': 0.20,
            'liver': 0.15,
            'parkinsons': 0.15
        }
    
    def calculate_health_score(self, predictions):
        """Calculate overall health score based on disease predictions"""
        total_risk = 0
        
        for disease, (prediction, probability) in predictions.items():
            if prediction == 1:  # Disease detected
                risk_factor = probability * self.disease_weights[disease]
                total_risk += risk_factor
        
        # Convert to health score (0-100, higher is better)
        health_score = max(0, 100 - (total_risk * 100))
        return round(health_score, 1)
    
    def get_health_status(self, health_score):
        """Get health status based on score"""
        if health_score >= 85:
            return "Excellent", "🟢"
        elif health_score >= 70:
            return "Good", "🟡"
        elif health_score >= 50:
            return "Moderate Risk", "🟠"
        else:
            return "High Risk", "🔴"
    
    def get_bmi_category(self, weight, height):
        """Calculate BMI and category"""
        bmi = weight / ((height/100) ** 2)
        
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
        
        return round(bmi, 1), category
    
    def get_health_tips(self, predictions, health_score):
        """Generate personalized health tips"""
        tips = []
        
        # General tips based on health score
        if health_score < 50:
            tips.append("🚨 Immediate medical consultation recommended")
            tips.append("📋 Regular health monitoring is crucial")
        elif health_score < 70:
            tips.append("⚠️ Consider lifestyle modifications")
            tips.append("🏥 Schedule regular check-ups")
        
        # Disease-specific tips
        for disease, (prediction, probability) in predictions.items():
            if prediction == 1:
                if disease == 'diabetes':
                    tips.extend([
                        "🍎 Monitor blood sugar levels regularly",
                        "🥗 Follow a balanced, low-sugar diet",
                        "🚶‍♂️ Engage in regular physical activity"
                    ])
                elif disease == 'heart':
                    tips.extend([
                        "❤️ Monitor blood pressure regularly",
                        "🧂 Reduce sodium intake",
                        "🏃‍♀️ Include cardio exercises in routine"
                    ])
                elif disease == 'kidney':
                    tips.extend([
                        "💧 Stay well hydrated",
                        "🧂 Limit salt and protein intake",
                        "💊 Avoid over-the-counter pain medications"
                    ])
                elif disease == 'liver':
                    tips.extend([
                        "🚫 Avoid alcohol consumption",
                        "💊 Be cautious with medications",
                        "🥬 Include liver-friendly foods in diet"
                    ])
                elif disease == 'parkinsons':
                    tips.extend([
                        "🧠 Engage in cognitive exercises",
                        "🤸‍♂️ Practice balance and coordination exercises",
                        "💊 Follow prescribed medication schedule"
                    ])
        
        # General wellness tips
        if not any(pred[0] == 1 for pred in predictions.values()):
            tips.extend([
                "✅ Maintain current healthy lifestyle",
                "🏃‍♀️ Continue regular exercise",
                "🥗 Keep eating balanced meals",
                "😴 Ensure adequate sleep (7-8 hours)"
            ])
        
        return tips[:8]  # Limit to 8 tips
    
    def get_risk_factors(self, disease, input_data, feature_names):
        """Identify key risk factors for a disease"""
        risk_factors = []
        
        if disease == 'diabetes':
            if input_data[feature_names.index('Glucose')] > 140:
                risk_factors.append("High glucose levels")
            if input_data[feature_names.index('BMI')] > 30:
                risk_factors.append("High BMI")
            if input_data[feature_names.index('Age')] > 45:
                risk_factors.append("Age factor")
        
        elif disease == 'heart':
            if input_data[feature_names.index('age')] > 55:
                risk_factors.append("Age factor")
            if input_data[feature_names.index('trestbps')] > 140:
                risk_factors.append("High blood pressure")
            if input_data[feature_names.index('chol')] > 240:
                risk_factors.append("High cholesterol")
        
        return risk_factors
import streamlit as st

class SymptomChatbot:
    def __init__(self):
        self.symptoms_db = {
            'diabetes': {
                'symptoms': [
                    'frequent urination', 'excessive thirst', 'unexplained weight loss',
                    'fatigue', 'blurred vision', 'slow healing wounds', 'tingling hands/feet'
                ],
                'questions': [
                    "Do you experience frequent urination?",
                    "Have you noticed excessive thirst lately?",
                    "Are you experiencing unexplained weight loss?",
                    "Do you feel unusually tired or fatigued?",
                    "Have you noticed blurred vision?",
                    "Do cuts or wounds heal slowly?",
                    "Do you experience tingling in hands or feet?"
                ]
            },
            'heart': {
                'symptoms': [
                    'chest pain', 'shortness of breath', 'fatigue', 'dizziness',
                    'rapid heartbeat', 'swelling legs', 'nausea'
                ],
                'questions': [
                    "Do you experience chest pain or discomfort?",
                    "Have you noticed shortness of breath?",
                    "Do you feel unusually tired during normal activities?",
                    "Do you experience dizziness or lightheadedness?",
                    "Have you noticed rapid or irregular heartbeat?",
                    "Do you have swelling in legs, ankles, or feet?",
                    "Do you experience nausea or loss of appetite?"
                ]
            },
            'kidney': {
                'symptoms': [
                    'decreased urination', 'swelling', 'fatigue', 'nausea',
                    'back pain', 'foamy urine', 'high blood pressure'
                ],
                'questions': [
                    "Have you noticed decreased urination?",
                    "Do you have swelling in face, hands, or feet?",
                    "Are you experiencing persistent fatigue?",
                    "Do you feel nauseous or have vomiting?",
                    "Do you have pain in your back or sides?",
                    "Have you noticed foamy or bubbly urine?",
                    "Do you have high blood pressure?"
                ]
            },
            'liver': {
                'symptoms': [
                    'jaundice', 'abdominal pain', 'swelling abdomen', 'fatigue',
                    'nausea', 'loss of appetite', 'dark urine'
                ],
                'questions': [
                    "Have you noticed yellowing of skin or eyes?",
                    "Do you experience pain in the upper right abdomen?",
                    "Do you have abdominal swelling?",
                    "Are you experiencing persistent fatigue?",
                    "Do you feel nauseous or have vomiting?",
                    "Have you lost your appetite?",
                    "Have you noticed dark-colored urine?"
                ]
            },
            'parkinsons': {
                'symptoms': [
                    'tremor', 'stiffness', 'slow movement', 'balance problems',
                    'speech changes', 'writing changes', 'facial expression changes'
                ],
                'questions': [
                    "Do you experience tremor or shaking in hands?",
                    "Have you noticed muscle stiffness?",
                    "Are your movements slower than usual?",
                    "Do you have balance or coordination problems?",
                    "Have you noticed changes in your speech?",
                    "Has your handwriting become smaller or cramped?",
                    "Have others noticed changes in your facial expressions?"
                ]
            }
        }
        
        if 'chat_state' not in st.session_state:
            st.session_state.chat_state = {
                'current_disease': None,
                'question_index': 0,
                'responses': {},
                'chat_history': [],
                'assessment_complete': False
            }
    
    def start_assessment(self):
        """Start symptom assessment"""
        st.session_state.chat_state = {
            'current_disease': 'diabetes',
            'question_index': 0,
            'responses': {},
            'chat_history': [{"role": "assistant", "content": "Hello! I'm your AI Health Assistant. I'll ask you some questions about symptoms to help assess your health. Let's start with diabetes-related symptoms."}],
            'assessment_complete': False
        }
    
    def get_current_question(self):
        """Get current question based on state"""
        state = st.session_state.chat_state
        
        if state['assessment_complete']:
            return None
        
        if state['current_disease'] and state['question_index'] < len(self.symptoms_db[state['current_disease']]['questions']):
            return self.symptoms_db[state['current_disease']]['questions'][state['question_index']]
        
        return None
    
    def process_response(self, user_response):
        """Process user response and move to next question"""
        state = st.session_state.chat_state
        
        if not state['current_disease']:
            return "Please start the assessment first."
        
        # Store response
        disease = state['current_disease']
        question_idx = state['question_index']
        
        if disease not in state['responses']:
            state['responses'][disease] = []
        
        # Convert response to boolean
        response_bool = user_response.lower() in ['yes', 'y', 'true', '1']
        state['responses'][disease].append(response_bool)
        
        # Add to chat history
        state['chat_history'].append({"role": "user", "content": user_response})
        
        # Move to next question or disease
        state['question_index'] += 1
        
        # Check if current disease assessment is complete
        if state['question_index'] >= len(self.symptoms_db[disease]['questions']):
            # Move to next disease
            diseases = list(self.symptoms_db.keys())
            current_idx = diseases.index(disease)
            
            if current_idx < len(diseases) - 1:
                state['current_disease'] = diseases[current_idx + 1]
                state['question_index'] = 0
                next_question = f"Now let's check for {state['current_disease']} symptoms. " + self.get_current_question()
            else:
                # Assessment complete
                state['assessment_complete'] = True
                next_question = "Assessment complete! Based on your responses, here's what I found:"
        else:
            next_question = self.get_current_question()
        
        state['chat_history'].append({"role": "assistant", "content": next_question})
        return next_question
    
    def get_assessment_results(self):
        """Analyze responses and provide assessment"""
        state = st.session_state.chat_state
        results = {}
        
        for disease, responses in state['responses'].items():
            positive_symptoms = sum(responses)
            total_symptoms = len(responses)
            risk_percentage = (positive_symptoms / total_symptoms) * 100
            
            if risk_percentage >= 60:
                risk_level = "High"
            elif risk_percentage >= 30:
                risk_level = "Moderate"
            else:
                risk_level = "Low"
            
            results[disease] = {
                'positive_symptoms': positive_symptoms,
                'total_symptoms': total_symptoms,
                'risk_percentage': risk_percentage,
                'risk_level': risk_level
            }
        
        return results
    
    def get_recommendations(self, results):
        """Get recommendations based on assessment"""
        recommendations = []
        
        high_risk_diseases = [disease for disease, data in results.items() if data['risk_level'] == 'High']
        moderate_risk_diseases = [disease for disease, data in results.items() if data['risk_level'] == 'Moderate']
        
        if high_risk_diseases:
            recommendations.append(f"🚨 High risk detected for: {', '.join(high_risk_diseases)}")
            recommendations.append("📋 Immediate medical consultation recommended")
            recommendations.append("🏥 Consider visiting a specialist")
        
        if moderate_risk_diseases:
            recommendations.append(f"⚠️ Moderate risk for: {', '.join(moderate_risk_diseases)}")
            recommendations.append("📅 Schedule a routine check-up")
            recommendations.append("👀 Monitor symptoms closely")
        
        if not high_risk_diseases and not moderate_risk_diseases:
            recommendations.append("✅ Low risk detected for all conditions")
            recommendations.append("🏃♀️ Maintain healthy lifestyle")
            recommendations.append("📅 Continue regular health check-ups")
        
        return recommendations
    
    def reset_chat(self):
        """Reset chat state"""
        st.session_state.chat_state = {
            'current_disease': None,
            'question_index': 0,
            'responses': {},
            'chat_history': [],
            'assessment_complete': False
        }
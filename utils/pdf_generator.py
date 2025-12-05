from fpdf import FPDF
import datetime
import os

class HealthReportPDF:
    def __init__(self):
        self.pdf = FPDF()
        self.pdf.add_page()
        self.pdf.set_auto_page_break(auto=True, margin=15)
    
    def add_header(self):
        """Add report header"""
        self.pdf.set_font('Arial', 'B', 20)
        self.pdf.set_text_color(0, 100, 200)
        self.pdf.cell(0, 15, 'Medical Health Report', 0, 1, 'C')
        
        self.pdf.set_font('Arial', '', 12)
        self.pdf.set_text_color(0, 0, 0)
        self.pdf.cell(0, 10, f'Generated on: {datetime.datetime.now().strftime("%B %d, %Y at %I:%M %p")}', 0, 1, 'C')
        self.pdf.ln(10)
    
    def add_patient_info(self, patient_data):
        """Add patient information section"""
        self.pdf.set_font('Arial', 'B', 14)
        self.pdf.set_text_color(0, 100, 0)
        self.pdf.cell(0, 10, 'Patient Information', 0, 1)
        self.pdf.line(10, self.pdf.get_y(), 200, self.pdf.get_y())
        self.pdf.ln(5)
        
        self.pdf.set_font('Arial', '', 11)
        self.pdf.set_text_color(0, 0, 0)
        
        info_items = [
            f"Name: {patient_data.get('name', 'N/A')}",
            f"Age: {patient_data.get('age', 'N/A')} years",
            f"Gender: {patient_data.get('gender', 'N/A')}",
            f"Contact: {patient_data.get('contact', 'N/A')}"
        ]
        
        for item in info_items:
            self.pdf.cell(0, 8, item, 0, 1)
        self.pdf.ln(5)
    
    def add_health_score(self, health_score, status, emoji):
        """Add health score section"""
        self.pdf.set_font('Arial', 'B', 14)
        self.pdf.set_text_color(200, 0, 0)
        self.pdf.cell(0, 10, 'AI Health Score', 0, 1)
        self.pdf.line(10, self.pdf.get_y(), 200, self.pdf.get_y())
        self.pdf.ln(5)
        
        # Health score box
        self.pdf.set_font('Arial', 'B', 24)
        if health_score >= 70:
            self.pdf.set_text_color(0, 150, 0)
        elif health_score >= 50:
            self.pdf.set_text_color(255, 165, 0)
        else:
            self.pdf.set_text_color(255, 0, 0)
        
        self.pdf.cell(0, 15, f'{health_score}/100', 0, 1, 'C')
        
        self.pdf.set_font('Arial', 'B', 14)
        self.pdf.set_text_color(0, 0, 0)
        self.pdf.cell(0, 10, f'Status: {status}', 0, 1, 'C')
        self.pdf.ln(5)
    
    def add_predictions(self, predictions):
        """Add disease predictions section"""
        self.pdf.set_font('Arial', 'B', 14)
        self.pdf.set_text_color(0, 0, 200)
        self.pdf.cell(0, 10, 'Disease Risk Assessment', 0, 1)
        self.pdf.line(10, self.pdf.get_y(), 200, self.pdf.get_y())
        self.pdf.ln(5)
        
        self.pdf.set_font('Arial', '', 11)
        self.pdf.set_text_color(0, 0, 0)
        
        for disease, (prediction, probability) in predictions.items():
            risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
            confidence = f"{probability*100:.1f}%"
            
            # Disease name
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(60, 8, f'{disease.title()}:', 0, 0)
            
            # Risk level with color
            if prediction == 1:
                self.pdf.set_text_color(255, 0, 0)
            else:
                self.pdf.set_text_color(0, 150, 0)
            
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(50, 8, risk_level, 0, 0)
            
            # Confidence
            self.pdf.set_text_color(0, 0, 0)
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, f'(Confidence: {confidence})', 0, 1)
        
        self.pdf.ln(5)
    
    def add_health_tips(self, tips):
        """Add health tips section"""
        self.pdf.set_font('Arial', 'B', 14)
        self.pdf.set_text_color(0, 150, 0)
        self.pdf.cell(0, 10, 'Personalized Health Recommendations', 0, 1)
        self.pdf.line(10, self.pdf.get_y(), 200, self.pdf.get_y())
        self.pdf.ln(5)
        
        self.pdf.set_font('Arial', '', 11)
        self.pdf.set_text_color(0, 0, 0)
        
        for i, tip in enumerate(tips, 1):
            # Remove emoji for PDF compatibility
            clean_tip = ''.join(char for char in tip if ord(char) < 128)
            self.pdf.cell(10, 8, f'{i}.', 0, 0)
            
            # Handle long tips with text wrapping
            if len(clean_tip) > 70:
                words = clean_tip.split()
                line = ""
                for word in words:
                    if len(line + word) < 70:
                        line += word + " "
                    else:
                        self.pdf.cell(0, 8, line.strip(), 0, 1)
                        self.pdf.cell(10, 8, '', 0, 0)  # Indent
                        line = word + " "
                if line:
                    self.pdf.cell(0, 8, line.strip(), 0, 1)
            else:
                self.pdf.cell(0, 8, clean_tip, 0, 1)
        
        self.pdf.ln(5)
    
    def add_disclaimer(self):
        """Add medical disclaimer"""
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.set_text_color(255, 0, 0)
        self.pdf.cell(0, 10, 'IMPORTANT DISCLAIMER', 0, 1, 'C')
        
        self.pdf.set_font('Arial', '', 10)
        self.pdf.set_text_color(0, 0, 0)
        
        disclaimer_text = [
            "This report is generated by an AI system for informational purposes only.",
            "It should NOT be used as a substitute for professional medical advice,",
            "diagnosis, or treatment. Always consult with qualified healthcare",
            "professionals for medical concerns. The predictions are based on",
            "statistical models and may not reflect actual medical conditions."
        ]
        
        for line in disclaimer_text:
            self.pdf.cell(0, 6, line, 0, 1, 'C')
    
    def save_report(self, filename, patient_data, health_score, status, emoji, predictions, tips):
        """Generate and save complete health report"""
        self.add_header()
        self.add_patient_info(patient_data)
        self.add_health_score(health_score, status, emoji)
        self.add_predictions(predictions)
        self.add_health_tips(tips)
        self.add_disclaimer()
        
        # Ensure reports directory exists
        os.makedirs('reports', exist_ok=True)
        filepath = f'reports/{filename}'
        
        self.pdf.output(filepath)
        return filepath
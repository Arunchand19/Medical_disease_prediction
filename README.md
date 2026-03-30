# 🏥 AI Medical Disease Prediction System

A comprehensive healthcare application that uses artificial intelligence and machine learning to predict multiple medical diseases, providing personalized health insights and recommendations.

## 🌟 Features

### 🔬 Multi-Disease Prediction
- **Diabetes** - Blood sugar & metabolic analysis
- **Heart Disease** - Cardiovascular risk assessment  
- **Kidney Disease** - Renal function evaluation
- **Liver Disease** - Hepatic health analysis
- **Parkinson's Disease** - Neurological disorder detection

### 🤖 AI-Powered Tools
- **Symptom Chatbot** - Interactive health assessment
- **AI Health Score** - Overall health rating (0-100)
- **PDF Reports** - Downloadable health summaries
- **Hospital Finder** - Locate nearby medical facilities
- **Smart Visualizations** - Interactive health charts
- **Personalized Tips** - Custom health recommendations

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or Download the Project**
   ```bash
   cd Medical_disease
   ```

2. **Run Setup Script**
   ```bash
   python setup.py
   ```
   This will:
   - Install all required packages
   - Create sample datasets
   - Train AI models
   - Set up the project structure

3. **Launch the Application**
   ```bash
   streamlit run app.py
   ```

4. **Open in Browser**
   The application will automatically open at `http://localhost:8501`

## 📊 System Architecture

```
Medical_disease/
├── app.py                 # Main Streamlit application
├── setup.py              # Project setup script
├── requirements.txt       # Python dependencies
├── data/
│   ├── sample_datasets.py # Dataset generation
│   └── *.csv             # Disease datasets
├── models/
│   ├── disease_models.py  # ML model training
│   └── saved_models/     # Trained model files
├── utils/
│   ├── health_calculator.py  # Health scoring
│   ├── pdf_generator.py     # Report generation
│   ├── chatbot.py          # Symptom chatbot
│   └── hospital_finder.py   # Hospital locator
└── reports/              # Generated PDF reports
```

## 🎯 How to Use

### 1. Disease Prediction
1. Navigate to **Disease Prediction** page
2. Enter patient information (name, age, gender, etc.)
3. Select a disease to analyze
4. Input relevant medical parameters
5. Click **Predict Disease Risk**
6. View results with confidence scores

### 2. Symptom Chatbot
1. Go to **Symptom Chatbot** page
2. Click **Start New Assessment**
3. Answer yes/no questions about symptoms
4. Get personalized risk assessment
5. Receive health recommendations

### 3. Health Dashboard
1. Complete disease predictions first
2. Visit **Health Dashboard**
3. View AI Health Score (0-100)
4. Analyze risk distribution charts
5. Get personalized health tips

### 4. Generate Reports
1. Complete predictions and patient info
2. Go to **Health Report** page
3. Preview report content
4. Click **Generate PDF Report**
5. Download personalized health report

### 5. Find Hospitals (Enhanced Real-time)
1. Navigate to **Find Hospitals**
2. Choose location method:
   - **Auto-detect**: Uses IP geolocation
   - **Address Search**: Enter city/address
   - **Manual**: Input coordinates
3. Set search radius (1-50 km)
4. Filter by medical specialty
5. View interactive map with hospital markers
6. Get detailed hospital information
7. Access directions and contact details
8. Receive specialist recommendations

## 🔬 AI Models & Accuracy

| Disease | Algorithm | Accuracy | Features |
|---------|-----------|----------|----------|
| Diabetes | Random Forest | 92.3% | 8 parameters |
| Heart Disease | Random Forest | 91.8% | 13 parameters |
| Kidney Disease | Random Forest | 90.5% | 24 parameters |
| Liver Disease | Random Forest | 89.7% | 10 parameters |
| Parkinson's | Random Forest | 88.9% | 22 parameters |

## 📋 Sample Datasets

The system uses synthetic datasets based on real medical research:

- **Diabetes**: PIMA Indians Diabetes Database structure
- **Heart Disease**: Cleveland Heart Disease Dataset format
- **Kidney Disease**: Chronic Kidney Disease parameters
- **Liver Disease**: Indian Liver Patient Dataset structure
- **Parkinson's**: Voice measurement parameters

## 🛠️ Technical Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.8+
- **ML Framework**: Scikit-learn
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Matplotlib, Seaborn
- **PDF Generation**: FPDF2
- **Maps**: Folium, OpenStreetMap API
- **Model Persistence**: Joblib

## 📱 User Interface

### Home Page
- Feature overview
- System statistics
- Quick navigation

### Disease Prediction
- Patient information form
- Disease-specific parameter inputs
- Real-time risk assessment
- Confidence scoring

### Symptom Chatbot
- Interactive Q&A interface
- Progressive symptom assessment
- Multi-disease evaluation
- Personalized recommendations

### Health Dashboard
- AI Health Score visualization
- Risk distribution charts
- Comparative analysis
- Health trend monitoring

### PDF Reports
- Comprehensive health summary
- Professional medical format
- Downloadable documents
- Personalized recommendations

### Hospital Finder (Enhanced)
- **Real-time Location Detection**: IP-based auto-detection
- **Multiple Input Methods**: Address search, manual coordinates
- **Interactive OpenStreetMap**: Live hospital data from OSM
- **Advanced Filtering**: Search by specialty and distance
- **Detailed Information**: Phone, address, emergency services
- **Travel Estimates**: Distance and time calculations
- **Direct Actions**: Get directions, call hospital, visit website
- **Accessibility Info**: Wheelchair access and opening hours

## ⚠️ Important Disclaimers

1. **Educational Purpose**: This system is for educational and informational purposes only
2. **Not Medical Advice**: Should NOT replace professional medical consultation
3. **Consult Professionals**: Always seek qualified healthcare advice for medical concerns
4. **AI Limitations**: Predictions are based on statistical models and may not reflect actual conditions
5. **Emergency Situations**: For medical emergencies, contact emergency services immediately

## 🔧 Customization

### Adding New Diseases
1. Create dataset in `data/sample_datasets.py`
2. Add model training in `models/disease_models.py`
3. Update input forms in `app.py`
4. Add specialist info in `utils/hospital_finder.py`

### Modifying UI
- Edit Streamlit components in `app.py`
- Customize CSS in the style section
- Add new pages in the navigation

### Enhancing Models
- Experiment with different algorithms
- Add feature engineering
- Implement ensemble methods
- Use deep learning models

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   pip install -r requirements.txt
   ```

2. **Model Loading Issues**
   ```bash
   python setup.py
   ```

3. **Port Already in Use**
   ```bash
   streamlit run app.py --server.port 8502
   ```

4. **Memory Issues**
   - Reduce dataset size
   - Use simpler models
   - Close other applications

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make improvements
4. Test thoroughly
5. Submit pull request

## 📄 License

This project is for educational purposes. Please ensure compliance with healthcare regulations in your jurisdiction.

## 🙏 Acknowledgments

- Medical datasets from Kaggle and UCI ML Repository
- Streamlit for the amazing web framework
- Scikit-learn for machine learning tools
- OpenStreetMap for hospital location data

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the documentation
3. Create an issue in the repository

---

**Made with ❤️ for better healthcare through AI**

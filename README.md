# Disease Detector System

A comprehensive symptom-based disease identification tool that helps detect potential diseases based on user-provided symptoms. This system includes both a command-line interface (CLI) and a web-based interface built with Flask.

## ⚠️ Medical Disclaimer

**IMPORTANT:** This tool is for educational and informational purposes only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.

## Features

- 🏥 **20+ Disease Database**: Comprehensive collection of common diseases with detailed symptom profiles
- 🔍 **Smart Symptom Matching**: Intelligent algorithm that matches user symptoms with disease profiles
- 📊 **Match Percentage**: Shows confidence level for each potential disease
- 💊 **Severity Indicators**: Categorizes diseases by severity (mild, moderate, severe)
- 📋 **Recommendations**: Provides actionable advice for each detected condition
- 🖥️ **Dual Interface**: Both CLI and web-based interfaces available
- 📱 **Responsive Design**: Mobile-friendly web interface

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/alenpaul418-lgtm/alpha.git
cd alpha
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Web Interface

1. Start the Flask web server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter your symptoms in the input field and click "Add Symptom"

4. Click "Detect Disease" to analyze your symptoms

5. View the results with match percentages, descriptions, and recommendations

### Command-Line Interface (CLI)

#### Interactive Mode (Default)

Run the CLI without arguments for an interactive experience:

```bash
python cli.py
```

Follow the on-screen prompts to:
- Enter symptoms one by one
- View available symptoms in the database
- Get disease detection results

#### Command-Line Mode

Provide symptoms directly as arguments:

```bash
python cli.py fever cough headache
```

```bash
python cli.py "sore throat" "runny nose" fatigue
```

#### View Available Symptoms

Display all symptoms in the database:

```bash
python cli.py --symptoms
```

or

```bash
python cli.py -s
```

#### Help

Display usage information:

```bash
python cli.py --help
```

or

```bash
python cli.py -h
```

## Disease Database

The system includes 20+ diseases covering various categories:

### Respiratory Diseases
- Common Cold
- Influenza (Flu)
- COVID-19
- Bronchitis
- Pneumonia
- Sinusitis
- Asthma Attack

### Infections
- Strep Throat
- Chickenpox
- Conjunctivitis (Pink Eye)
- Urinary Tract Infection
- Food Poisoning

### Chronic Conditions
- Hypertension
- Diabetes (Type 2)
- Anemia

### Other Conditions
- Migraine
- Allergic Rhinitis
- Gastroenteritis
- Anxiety Disorder
- Dehydration

Each disease entry includes:
- List of associated symptoms
- Detailed description
- Severity level
- Recommended actions

## How It Works

1. **Symptom Input**: User enters symptoms through CLI or web interface
2. **Normalization**: System normalizes symptom text for better matching
3. **Matching Algorithm**: Compares user symptoms with disease symptom profiles
4. **Scoring**: Calculates match percentage based on symptom overlap
5. **Ranking**: Results are sorted by match percentage
6. **Display**: Shows top matches with detailed information

### Match Percentage Calculation

The match percentage is calculated as:
```
Match % = (Matched Symptoms / Total Disease Symptoms) × 100
```

### Interpretation Guide

- **50%+ Match**: High confidence - Strong symptom overlap
- **30-49% Match**: Moderate confidence - Significant symptom overlap
- **Below 30%**: Lower confidence - Partial symptom match

## Project Structure

```
alpha/
│
├── disease_database.py      # Disease and symptom database
├── disease_detector.py      # Core detection logic
├── cli.py                   # Command-line interface
├── app.py                   # Flask web application
├── requirements.txt         # Python dependencies
├── README.md               # This file
│
└── templates/              # HTML templates for web interface
    ├── index.html         # Main page
    └── about.html         # About page
```

## API Endpoints (Web Interface)

### GET `/`
Main application page

### GET `/api/symptoms`
Returns list of all available symptoms in the database

**Response:**
```json
{
  "success": true,
  "symptoms": ["fever", "cough", "headache", ...],
  "count": 150
}
```

### GET `/api/diseases`
Returns list of all diseases in the database

**Response:**
```json
{
  "success": true,
  "diseases": ["Common Cold", "Influenza", ...],
  "count": 20
}
```

### POST `/api/detect`
Detect diseases based on provided symptoms

**Request Body:**
```json
{
  "symptoms": ["fever", "cough", "headache"],
  "top_n": 5
}
```

**Response:**
```json
{
  "success": true,
  "symptoms_provided": ["fever", "cough", "headache"],
  "matches_found": 5,
  "results": [
    {
      "disease": "Influenza (Flu)",
      "match_percentage": 62.5,
      "matched_symptoms": ["fever", "cough", "headache"],
      "total_disease_symptoms": 8,
      "description": "A viral infection...",
      "severity": "moderate",
      "recommendations": [...]
    }
  ]
}
```

## Examples

### Example 1: Common Cold Symptoms

**Input:** runny nose, sneezing, sore throat, cough

**Expected Results:**
- Common Cold (high match)
- Allergic Rhinitis (moderate match)
- Influenza (lower match)

### Example 2: Flu Symptoms

**Input:** high fever, chills, muscle aches, headache, fatigue

**Expected Results:**
- Influenza (Flu) (high match)
- COVID-19 (moderate match)
- Common Cold (lower match)

### Example 3: Digestive Issues

**Input:** nausea, vomiting, diarrhea, stomach cramps

**Expected Results:**
- Gastroenteritis (high match)
- Food Poisoning (high match)

## Development

### Adding New Diseases

To add a new disease to the database:

1. Open [`disease_database.py`](disease_database.py:1)
2. Add a new entry to the [`DISEASE_DATABASE`](disease_database.py:7) dictionary:

```python
"Disease Name": {
    "symptoms": ["symptom1", "symptom2", "symptom3"],
    "description": "Disease description",
    "severity": "mild|moderate|severe",
    "recommendations": [
        "Recommendation 1",
        "Recommendation 2",
    ]
}
```

### Running Tests

Test the CLI with sample symptoms:

```bash
python cli.py fever cough "sore throat"
```

Test the web interface:

```bash
python app.py
# Visit http://localhost:5000 in your browser
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available for educational purposes.

## Acknowledgments

- Built with Python and Flask
- Designed for educational and informational purposes
- Medical information compiled from publicly available health resources

## Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

---

**Remember:** This tool provides preliminary information only. Always consult healthcare professionals for medical advice and diagnosis.

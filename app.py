"""
Disease Detector Web Application
Flask-based web interface for the disease detection system
"""

from flask import Flask, render_template, request, jsonify
from disease_detector import DiseaseDetector
from disease_database import get_all_symptoms, get_all_diseases

app = Flask(__name__)
detector = DiseaseDetector()


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/symptoms')
def get_symptoms():
    """API endpoint to get all available symptoms"""
    symptoms = get_all_symptoms()
    return jsonify({
        'success': True,
        'symptoms': symptoms,
        'count': len(symptoms)
    })


@app.route('/api/diseases')
def get_diseases():
    """API endpoint to get all available diseases"""
    diseases = get_all_diseases()
    return jsonify({
        'success': True,
        'diseases': diseases,
        'count': len(diseases)
    })


@app.route('/api/detect', methods=['POST'])
def detect_disease():
    """
    API endpoint to detect diseases based on symptoms
    Expects JSON: {"symptoms": ["symptom1", "symptom2", ...]}
    """
    try:
        data = request.get_json()
        
        if not data or 'symptoms' not in data:
            return jsonify({
                'success': False,
                'error': 'No symptoms provided'
            }), 400
        
        symptoms = data.get('symptoms', [])
        
        if not symptoms or not isinstance(symptoms, list):
            return jsonify({
                'success': False,
                'error': 'Symptoms must be a non-empty list'
            }), 400
        
        # Get top matches
        top_n = data.get('top_n', 5)
        results = detector.get_top_matches(symptoms, top_n=top_n)
        
        return jsonify({
            'success': True,
            'symptoms_provided': symptoms,
            'matches_found': len(results),
            'results': results
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/about')
def about():
    """Render the about page"""
    return render_template('about.html')


@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

from flask import Flask, render_template, request, jsonify
from knowledge_base import KnowledgeBase
from inference_engine import InferenceEngine

app = Flask(__name__)

# Initialize system components
kb = KnowledgeBase()
inference_engine = InferenceEngine(kb)

@app.route('/')
def index():
    """Serve the main interface"""
    return render_template('index.html')

@app.route('/diagnose', methods=['POST'])
def diagnose():
    """
    Handle diagnosis requests
    Implements forward chaining with conflict resolution
    """
    try:
        # Get user input from JSON request
        crop_type = request.json.get('crop_type')
        symptoms = request.json.get('symptoms', [])
        weather = request.json.get('weather', [])
        
        # Validate input
        if not crop_type:
            return jsonify({'success': False, 'message': 'Please select a crop type.'})
        
        if not symptoms:
            return jsonify({'success': False, 'message': 'Please select at least one symptom.'})
        
        # Reset inference engine for new session
        inference_engine.reset()
        
        # Add facts to working memory
        inference_engine.add_facts(crop_type, symptoms, weather)
        
        # Perform diagnosis using forward chaining
        diagnoses = inference_engine.forward_chain()
        
        if diagnoses:
            primary_diagnosis = diagnoses[0]
            explanation = inference_engine.get_explanation(primary_diagnosis)
            
            result = {
                'success': True,
                'diagnosis': primary_diagnosis,
                'alternative_diagnoses': diagnoses[1:3],  # Top 2 alternatives
                'explanation': explanation
            }
        else:
            result = {
                'success': False,
                'message': 'No matching diagnosis found based on the symptoms provided. Please review symptoms or consult with an agricultural expert for on-site assessment.'
            }
        
        return jsonify(result)
    
    except Exception as e:
        app.logger.error(f'Diagnosis error: {str(e)}')
        return jsonify({'success': False, 'message': f'System error occurred. Please try again or contact support.'})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
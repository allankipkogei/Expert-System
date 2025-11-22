# Crop Disease Diagnostic Expert System (CDDES)

## Overview

The Crop Disease Diagnostic Expert System is an intelligent, rule-based system designed to support farmers, extension officers, and agricultural students by providing accurate diagnosis of common maize and bean diseases. The system integrates expert agricultural knowledge with automated reasoning to deliver fast, reliable, and user-friendly decision support.

**Important Note:** This system supports — not replaces — agricultural experts. For critical decisions, always consult with qualified agricultural professionals.

---

## System Architecture

### Core Components

#### 1. **User Interface (UI)**
- Simple, responsive web interface built with HTML/CSS/JavaScript
- Farmer-friendly design with icons and clear language
- Supports low-literacy users through visual indicators
- Features:
  - Crop type selection (Maize/Beans)
  - Symptom checklist with descriptions
  - Weather condition input
  - Clear diagnostic results with explanations

#### 2. **Knowledge Base (KB)**
Contains all domain knowledge:
- **Production Rules**: IF-THEN rules for disease diagnosis
- **Disease Profiles**: Comprehensive information including:
  - Disease name and causes
  - Symptoms list
  - Treatment recommendations
  - Prevention strategies
  - Severity levels
  - Affected growth stages
- **Heuristics**: Rules of thumb for weather-based diagnosis

**Supported Diseases:**
- **Maize:** Maize Streak Virus, Maize Lethal Necrosis, Gray Leaf Spot
- **Beans:** Bean Rust, Anthracnose, Angular Leaf Spot

#### 3. **Inference Engine**
Performs forward chaining reasoning with:
- **Pattern Matching**: Matches symptoms to rules
- **Conflict Resolution**: Selects best-fitting diagnosis
- **Scoring Mechanism**: Combines confidence, match ratio, and priority
- **Rule Prioritization**: Handles multiple matching rules

**Reasoning Strategy:** Forward Chaining (Data-driven)
- Starts from observed symptoms
- Moves forward to diagnosis
- Applies scoring for accuracy

#### 4. **Working Memory (Fact Base)**
- Temporarily stores user-entered symptoms
- Holds weather conditions
- Maintains intermediate reasoning facts
- Cleared after each diagnosis session

#### 5. **Explanation Facility**
Provides transparent reasoning:
- Fired rules and reasoning paths
- Matched symptoms analysis
- Confidence score explanation
- Justification for diagnosis

#### 6. **Knowledge Acquisition Module**
Enables agricultural experts to:
- Add new diagnostic rules
- Update disease profiles
- Validate rule consistency
- Test rules before deployment
- Export/import knowledge base
- No programming knowledge required

---

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Navigate to project directory:**
   ```bash
   cd crop_disease_expert_system
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the system:**
   - Open web browser
   - Navigate to: `http://localhost:5000`

---

## Usage Guide

### For Farmers and Extension Officers

#### Step 1: Select Crop Type
- Click on either "Maize" or "Beans" button
- The system will load relevant symptoms for that crop

#### Step 2: Select Observed Symptoms
- Review the symptom checklist
- Check all symptoms you observe on the crop
- Select at least one symptom to proceed

#### Step 3: Provide Weather Information (Optional)
- Select applicable weather conditions:
  - Humid Weather
  - Dry Weather
  - Recent Rain
  - Hot Temperature
- Weather data helps improve diagnosis accuracy

#### Step 4: Get Diagnosis
- Click "Diagnose Disease" button
- System processes symptoms using forward chaining
- Results displayed with:
  - Primary diagnosis with confidence level
  - Matched symptoms
  - Treatment recommendations
  - Prevention strategies
  - Alternative diagnoses (if applicable)
  - Explanation of reasoning

### For Agricultural Experts

#### Using the Knowledge Acquisition Module

**Add New Rules:**
```python
from knowledge_base import KnowledgeBase
from knowledge_acquisition import KnowledgeAcquisitionModule

kb = KnowledgeBase()
kam = KnowledgeAcquisitionModule(kb)

# Add a new rule
new_rule = {
    'name': 'New Disease Rule',
    'conditions': ['symptom1', 'symptom2', 'weather_condition'],
    'conclusion': 'disease_id',
    'confidence': 0.85,
    'priority': 1,
    'description': 'IF symptom1 AND symptom2 AND weather_condition THEN disease'
}

result = kam.add_rule('maize', new_rule)
print(result)
```

**Test Rules:**
```python
# Test a pending rule
test_result = kam.test_rule(
    rule_id=0,
    test_symptoms=['symptom1', 'symptom2'],
    test_weather=['humid_weather']
)
print(test_result)
```

**Export/Import Knowledge Base:**
```python
# Export rules
kam.export_rules_to_json('backup_rules.json')

# Import rules
kam.import_rules_from_json('backup_rules.json')
```

**Get Statistics:**
```python
stats = kam.get_statistics()
print(f"Total rules: {stats['total_rules']}")
print(f"Total diseases: {stats['total_diseases']}")
```

---

## Technical Details

### Rule Format

Production rules follow IF-THEN structure:

```python
{
    'name': 'Rule Name',
    'conditions': ['condition1', 'condition2', 'condition3'],
    'conclusion': 'disease_id',
    'confidence': 0.90,  # 0.0 to 1.0
    'priority': 1,        # 1 = highest priority
    'description': 'Human-readable IF-THEN statement'
}
```

### Confidence Scoring

The system calculates confidence scores using:

```
Score = Base_Confidence × Match_Ratio × Priority_Weight

Where:
- Base_Confidence: Rule's inherent confidence (0.0 - 1.0)
- Match_Ratio: Matched conditions / Total conditions
- Priority_Weight: 1.0 / priority (1/1, 1/2, 1/3, etc.)
```

**Heuristic Adjustments:**
- Weather condition matches boost confidence by 5%
- Maximum confidence capped at 100%

### Forward Chaining Process

1. **Initialize:** Load user facts into working memory
2. **Pattern Match:** Find rules with matching conditions
3. **Score:** Calculate confidence for each match
4. **Resolve Conflicts:** Keep highest-scoring rule per disease
5. **Apply Heuristics:** Adjust based on weather conditions
6. **Rank:** Sort diagnoses by final confidence score
7. **Explain:** Generate reasoning trace

---

## Project Structure

```
crop_disease_expert_system/
│
├── app.py                      # Flask web application
├── knowledge_base.py           # Knowledge base component
├── inference_engine.py         # Forward chaining engine
├── knowledge_acquisition.py    # Expert rule management
├── requirements.txt            # Python dependencies
│
├── templates/
│   ├── index.html             # Main interface
│   └── results.html           # Results display
│
└── static/
    ├── style.css              # Styling
    └── script.js              # Client-side logic
```

---

## Development Methodology

### Knowledge Collection
- Interviews with agricultural officers
- FAO crop disease manuals
- Agricultural research papers
- Field observations

### Rule Design
1. Transform expert knowledge into IF-THEN rules
2. Assign confidence scores based on reliability
3. Set priorities for conflict resolution
4. Add descriptive explanations

### Validation Process
1. **Testing:** Compare with real case studies
2. **Feedback:** Collect from farmers and experts
3. **Refinement:** Adjust rules and confidence scores
4. **Iteration:** Continuous improvement

### Quality Assurance
- Rule consistency checking
- Conflict detection
- Test environment for new rules
- Validation before deployment

---

## API Documentation

### Diagnosis Endpoint

**URL:** `/diagnose`  
**Method:** POST  
**Content-Type:** application/json

**Request Body:**
```json
{
  "crop_type": "maize",
  "symptoms": ["yellow_streaks", "stunted_growth"],
  "weather": ["humid_weather"]
}
```

**Success Response (200):**
```json
{
  "success": true,
  "diagnosis": {
    "disease_id": "maize_streak_virus",
    "disease_info": {
      "name": "Maize Streak Virus (MSV)",
      "causes": "...",
      "symptoms": [...],
      "treatment": "...",
      "prevention": "..."
    },
    "confidence": 0.95,
    "matched_symptoms": ["yellow_streaks", "stunted_growth"],
    "rule_name": "Maize Streak Virus Rule"
  },
  "alternative_diagnoses": [...],
  "explanation": {
    "reasoning_path": [...],
    "diagnosis_details": {...},
    "confidence_explanation": "..."
  }
}
```

**Error Response (200):**
```json
{
  "success": false,
  "message": "Error description"
}
```

---

## Extensibility

### Adding New Crops

1. Update `knowledge_base.py` with new crop rules
2. Add disease profiles for new diseases
3. Update UI with new crop option
4. Add symptom definitions in `script.js`

### Adding New Diseases

1. Create disease profile in `_initialize_disease_profiles()`
2. Add production rules in `_initialize_rules()`
3. Test with Knowledge Acquisition Module
4. Deploy after validation

### Integration Possibilities

- **Weather APIs:** Real-time weather data
- **Mobile Apps:** SMS/USSD integration
- **IoT Sensors:** Automated symptom detection
- **Database:** Persistent storage
- **Analytics:** Track diagnosis patterns

---

## Security and Privacy

- User data stored temporarily (session only)
- No personal information collected
- Working memory cleared after diagnosis
- Activity logging for system monitoring
- Secure file handling for rule import/export

---

## Limitations and Disclaimers

1. **Support Tool:** System supports but does not replace expert agronomists
2. **Accuracy:** Diagnosis accuracy depends on symptom selection quality
3. **Scope:** Currently limited to 6 diseases (3 maize, 3 beans)
4. **On-site Assessment:** Critical cases require professional inspection
5. **Treatment:** Always follow local agricultural extension guidelines

---

## Future Enhancements

- [ ] Image recognition for symptom detection
- [ ] Multi-language support
- [ ] Mobile application (Android/iOS)
- [ ] SMS-based diagnosis for offline areas
- [ ] Integration with weather APIs
- [ ] Pest identification module
- [ ] Historical diagnosis tracking
- [ ] Community feedback system
- [ ] Expanded crop coverage

---

## Testing

### Manual Testing Checklist

**Maize Streak Virus Test:**
- Select: Maize crop
- Symptoms: yellow_streaks, stunted_growth
- Expected: Maize Streak Virus diagnosis with ~95% confidence

**Bean Rust Test:**
- Select: Beans crop
- Symptoms: orange_pustules
- Weather: humid_weather
- Expected: Bean Rust diagnosis with high confidence

**No Match Test:**
- Select: Any crop
- Symptoms: Unrelated combinations
- Expected: "No matching diagnosis" message

### Unit Testing

Run tests with:
```bash
python -m pytest tests/
```

---

## Troubleshooting

### Common Issues

**Issue:** Application won't start
- **Solution:** Check Python version (3.7+) and install requirements

**Issue:** No diagnosis found
- **Solution:** Ensure at least one symptom is selected; verify symptom-disease mappings

**Issue:** Low confidence scores
- **Solution:** Select more specific symptoms; add weather conditions

**Issue:** Rule conflicts
- **Solution:** Use Knowledge Acquisition Module to identify and resolve conflicts

---

## Contributing

### For Developers
1. Fork the repository
2. Create feature branch
3. Implement changes with tests
4. Submit pull request with documentation

### For Agricultural Experts
1. Contact system administrators
2. Provide expert knowledge
3. Validate diagnoses
4. Suggest improvements

---

## License

This project is developed for educational and agricultural support purposes.

---

## Contact and Support

For technical support, feature requests, or agricultural knowledge contributions, please contact your local agricultural extension office or system administrators.

---

## Acknowledgments

- Agricultural extension officers for domain knowledge
- FAO for crop disease information
- Farmers for feedback and validation
- Development team for implementation

---

**Version:** 1.0  
**Last Updated:** November 2025  
**Status:** Production Ready

---

## References

1. FAO Crop Disease Manuals
2. Agricultural Research Centers
3. Field Study Reports
4. Expert Knowledge Interviews

#   E x p e r t - S y s t e m  
 
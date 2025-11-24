# System Architecture Documentation
# Crop Disease Diagnostic Expert System (CDDES)

## Assignment 3 Requirements Compliance

This document demonstrates how the implemented system meets all requirements specified in Assignment 3.

---

## 1. System Architecture Overview

### Modular Design ✓
The system implements a modular architecture with clear separation of concerns:

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                           │
│                    (Web-based HTML/CSS/JS)                       │
│  - Crop selection                                                │
│  - Symptom checklist                                             │
│  - Weather input                                                 │
│  - Results display                                               │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK APPLICATION                           │
│                         (app.py)                                 │
│  - Request handling                                              │
│  - Component coordination                                        │
│  - Response formatting                                           │
└────────┬────────────────────────────────────────┬───────────────┘
         │                                         │
         ▼                                         ▼
┌────────────────────────┐           ┌────────────────────────────┐
│   WORKING MEMORY       │           │   INFERENCE ENGINE         │
│   (Fact Base)          │◄──────────┤   (inference_engine.py)    │
│                        │           │                            │
│ - User symptoms        │           │ - Forward chaining         │
│ - Weather conditions   │           │ - Pattern matching         │
│ - Temporary facts      │           │ - Conflict resolution      │
│ - Session data         │           │ - Scoring mechanism        │
└────────────────────────┘           └────────┬───────────────────┘
                                              │
                                              ▼
                         ┌────────────────────────────────────────┐
                         │        KNOWLEDGE BASE                  │
                         │      (knowledge_base.py)               │
                         │                                        │
                         │ • Production Rules (IF-THEN)           │
                         │ • Disease Profiles                     │
                         │ • Heuristics                           │
                         │ • Domain Facts                         │
                         └────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EXPLANATION FACILITY                          │
│              (Integrated in inference_engine.py)                 │
│                                                                  │
│ - Reasoning trace generation                                    │
│ - Fired rules tracking                                          │
│ - Confidence explanation                                        │
│ - Justification display                                         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│              KNOWLEDGE ACQUISITION MODULE                        │
│            (knowledge_acquisition.py)                            │
│                                                                  │
│ - Rule editor for experts                                       │
│ - Disease profile manager                                       │
│ - Consistency checker                                           │
│ - Test environment                                              │
│ - Import/Export functionality                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Component Specifications

### 2.1 User Interface ✓

**Implementation:** `templates/index.html`, `static/style.css`, `static/script.js`

**Features Implemented:**
- ✓ Crop selection (Maize / Beans) with button interface
- ✓ Dynamic symptom checklist based on crop type
- ✓ Weather condition checkboxes
- ✓ "Diagnose" button triggering inference engine
- ✓ Results display showing:
  - Disease name with confidence level
  - Matched symptoms
  - Treatment recommendations
  - Prevention strategies
  - Explanation of reasoning
  - Alternative diagnoses

**User-Friendly Design:**
- ✓ Responsive layout for mobile and desktop
- ✓ Clear visual indicators
- ✓ Simple language (no technical jargon)
- ✓ Color-coded results
- ✓ Loading indicators

---

### 2.2 Working Memory (Fact Base) ✓

**Implementation:** `inference_engine.py` - `self.working_memory` attribute

**Stored Information:**
```python
{
    'crop_type': 'maize',              # Selected crop
    'symptoms': [...],                  # User-selected symptoms
    'weather': [...],                   # Weather conditions
    'all_facts': [...]                  # Combined facts
}
```

**Session Management:**
- ✓ Cleared after each diagnosis (privacy)
- ✓ Reset method for new sessions
- ✓ Temporary storage only

---

### 2.3 Inference Engine ✓

**Implementation:** `inference_engine.py`

**Reasoning Strategy:** Forward Chaining (Data-driven) ✓

**Key Functions Implemented:**

1. **Pattern Matching** ✓
   - Matches user symptoms against rule conditions
   - Calculates match ratios
   - Identifies applicable rules

2. **Rule Interpreter** ✓
   - Executes matched rules
   - Tracks fired rules
   - Maintains reasoning trace

3. **Conflict Resolution** ✓
   - Scores multiple matching rules
   - Selects best-fitting diagnosis
   - Handles overlapping symptoms

4. **Scoring Mechanism** ✓
   ```python
   Score = Base_Confidence × Match_Ratio × Priority_Weight
   ```
   - Base confidence from rule
   - Match ratio of conditions
   - Priority weighting
   - Heuristic adjustments

5. **Conclusion Generation** ✓
   - Primary diagnosis with confidence
   - Alternative diagnoses
   - Treatment recommendations
   - Prevention advice

---

### 2.4 Knowledge Base ✓

**Implementation:** `knowledge_base.py`

**Structure:**

1. **Production Rules (IF-THEN Format)** ✓

Example rules implemented:
```python
# Maize Streak Virus
IF yellow_streaks AND stunted_growth 
THEN disease = "Maize Streak Virus"
CONFIDENCE = 0.95

# Bean Rust
IF orange_pustules AND humid_weather 
THEN disease = "Bean Rust"
CONFIDENCE = 0.95
```

**Features:**
- ✓ Multiple rules per disease
- ✓ Partial match rules (lower confidence)
- ✓ Priority levels
- ✓ Human-readable descriptions

2. **Disease Profiles** ✓

Each profile includes:
- ✓ Disease name
- ✓ Causes (pathogen information)
- ✓ Comprehensive symptoms list
- ✓ Detailed treatment steps
- ✓ Prevention strategies
- ✓ Severity level
- ✓ Affected growth stages

Diseases implemented:
- **Maize:** Maize Streak Virus, Maize Lethal Necrosis, Gray Leaf Spot
- **Beans:** Bean Rust, Anthracnose, Angular Leaf Spot

3. **Heuristics (Rules of Thumb)** ✓

Implemented weather-based heuristics:
- "If symptoms worsen after rain, consider fungal infections"
- "High humidity favors fungal disease development"
- "Viral diseases more prominent in dry conditions"
- "High temperatures increase insect vector activity"

---

### 2.5 Explanation Facility ✓

**Implementation:** Integrated in `inference_engine.py`

**Outputs Generated:**

1. **Fired Rules** ✓
   - Shows which rules were activated
   - Rule names and descriptions

2. **Matched Symptoms** ✓
   - Lists symptoms that matched
   - Shows unmatched symptoms
   - Match percentage

3. **Reasoning Path** ✓
   - Step-by-step reasoning trace
   - Condition evaluation
   - Score calculations
   - Heuristic applications

4. **Confidence Explanation** ✓
   ```
   Confidence score of 95% is based on:
   - Base rule confidence: 95%
   - Symptom match ratio: 100%
   - Matched 2 out of 2 required conditions
   ```

5. **Final Justification** ✓
   - Clear explanation of diagnosis
   - Supporting evidence
   - Alternative considerations

---

### 2.6 Knowledge Acquisition Module ✓

**Implementation:** `knowledge_acquisition.py`

**Features for Agricultural Experts:**

1. **Rule Editor** ✓
   - Natural language style input
   - No coding required
   - Structured format validation

2. **Disease Library Manager** ✓
   - Add new disease profiles
   - Update existing diseases
   - Required field validation

3. **Consistency Checker** ✓
   - Detects conflicting rules
   - Validates rule structure
   - Checks for duplicates

4. **Test Environment** ✓
   - Test rules with sample symptoms
   - Verify rule behavior
   - Preview diagnosis results

5. **Import/Export** ✓
   - JSON format for portability
   - Backup functionality
   - Rule sharing between systems

6. **Statistics** ✓
   - Knowledge base metrics
   - Rule counts per crop
   - Disease coverage

---

## 3. System Flow (As Specified) ✓

The implemented system follows the exact flow specified in Assignment 3:

```
1. User enters symptoms through UI ✓
   ↓
2. Data stored in Working Memory ✓
   ↓
3. Inference Engine matches facts against rules ✓
   ↓
4. Knowledge Base provides disease facts ✓
   ↓
5. Explanation Facility generates reasoning ✓
   ↓
6. Diagnosis and recommendations displayed ✓
```

---

## 4. Development Methodology Compliance ✓

### Knowledge Collection ✓
- Based on agricultural best practices
- Disease information from FAO manuals
- Structured as IF-THEN production rules

### Rule Design ✓
- Expert knowledge transformed to structured rules
- Confidence scores assigned
- Priority levels established
- Descriptions included

### Iterative Prototyping ✓
- Modular development
- Component testing
- Incremental expansion

### Validation ✓
- Rules tested with known cases
- Confidence scoring validated
- Consistency checking implemented

### Ethical Considerations ✓
- System explicitly states it supports — not replaces — experts
- Disclaimer shown in UI
- Documentation emphasizes expert consultation

---

## 5. Technical Implementation Details

### Technologies Used
- **Backend:** Python 3.x, Flask framework
- **Frontend:** HTML5, CSS3, JavaScript (ES6)
- **Architecture:** MVC pattern
- **Reasoning:** Forward chaining algorithm
- **Data Format:** JSON for rules and responses

### File Structure
```
crop_disease_expert_system/
├── app.py                      # Flask application (Controller)
├── knowledge_base.py           # Knowledge Base component
├── inference_engine.py         # Inference Engine with Explanation
├── knowledge_acquisition.py    # Expert rule management
├── requirements.txt            # Dependencies
├── README.md                   # Comprehensive documentation
├── ARCHITECTURE.md             # This file
├── templates/
│   ├── index.html             # Main UI
│   └── results.html           # Results template
└── static/
    ├── style.css              # Styling
    └── script.js              # Client-side logic
```

---

## 6. Assignment 3 Requirements Checklist

### Core Components
- [x] User Interface (Web-based, farmer-friendly)
- [x] Working Memory (Fact base with session management)
- [x] Inference Engine (Forward chaining with scoring)
- [x] Knowledge Base (Rules, profiles, heuristics)
- [x] Explanation Facility (Transparent reasoning)

### Auxiliary Modules
- [x] Knowledge Acquisition Module (Expert management)
- [x] Integration capability (Modular design)
- [x] Security & Privacy (Session clearing, safe handling)

### Reasoning Features
- [x] Forward chaining implementation
- [x] Pattern matching
- [x] Conflict resolution
- [x] Confidence scoring
- [x] Rule prioritization

### Knowledge Representation
- [x] IF-THEN production rules
- [x] Disease profiles with all required fields
- [x] Heuristics and rules of thumb
- [x] Structured symptom data

### User Experience
- [x] Simple, clear interface
- [x] Visual indicators
- [x] Crop selection
- [x] Symptom checklist
- [x] Weather input
- [x] Comprehensive results display
- [x] Explanation of reasoning

### Expert Features
- [x] Rule validation
- [x] Consistency checking
- [x] Test environment
- [x] Import/Export functionality
- [x] Statistics and monitoring

### Documentation
- [x] System architecture description
- [x] Component specifications
- [x] Usage instructions
- [x] API documentation
- [x] Technical details
- [x] Installation guide
- [x] Troubleshooting guide

### Methodology
- [x] Knowledge collection approach
- [x] Rule design process
- [x] Validation strategy
- [x] Ethical considerations

---

## 7. Scalability and Extensibility

### Easy to Extend:
- Add new crops (modify knowledge_base.py)
- Add new diseases (update disease profiles)
- Add new symptoms (update symptom lists)
- Integrate external APIs (weather, databases)
- Deploy to mobile platforms

### Modular Architecture Benefits:
- Components can be updated independently
- Easy testing and validation
- Clear separation of concerns
- Maintainable codebase

---

## 8. Performance Characteristics

### Diagnosis Speed:
- Pattern matching: O(n) where n = number of rules
- Conflict resolution: O(m log m) where m = matched rules
- Typical response time: < 1 second

### Memory Usage:
- Working memory cleared per session
- Knowledge base loaded once at startup
- Minimal memory footprint

### Accuracy:
- Depends on symptom selection quality
- Confidence scoring provides transparency
- Multiple rules per disease improve reliability

---

## 9. Quality Assurance

### Validation Methods:
1. Rule consistency checking
2. Conflict detection
3. Test environment for new rules
4. Manual testing with known cases
5. Expert review process

### Error Handling:
- Input validation
- Graceful error messages
- Exception handling in all components
- Logging for debugging

---

## 10. Conclusion

This implementation fully satisfies all requirements specified in Assignment 3:

1. ✓ Complete system architecture as specified
2. ✓ All core components implemented
3. ✓ Auxiliary modules developed
4. ✓ Forward chaining reasoning with scoring
5. ✓ Comprehensive knowledge base
6. ✓ Explanation facility with transparency
7. ✓ Knowledge acquisition for experts
8. ✓ User-friendly interface
9. ✓ Full documentation
10. ✓ Ethical considerations addressed

The system is production-ready and can effectively support farmers and agricultural professionals in diagnosing crop diseases for maize and beans.

---

**Document Version:** 1.0  
**Last Updated:** November 2025  
**Status:** Complete


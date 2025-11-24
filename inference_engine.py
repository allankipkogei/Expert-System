class InferenceEngine:
    """
    Inference Engine Component
    Performs forward chaining reasoning with:
    - Pattern matching
    - Conflict resolution
    - Scoring mechanism
    - Rule prioritization
    """
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.working_memory = {}
        self.fired_rules = []
        self.reasoning_trace = []
    
    def reset(self):
        """Clear working memory for new session"""
        self.working_memory.clear()
        self.fired_rules.clear()
        self.reasoning_trace.clear()
    
    def add_facts(self, crop_type, symptoms, weather_conditions):
        """Add user inputs to working memory"""
        self.working_memory = {
            'crop_type': crop_type,
            'symptoms': symptoms,
            'weather': weather_conditions,
            'all_facts': symptoms + weather_conditions
        }
    
    def forward_chain(self):
        """Perform forward chaining reasoning with conflict resolution"""
        crop_type = self.working_memory.get('crop_type')
        current_facts = set(self.working_memory.get('all_facts', []))
        
        self.reasoning_trace.append(f"Starting diagnosis for {crop_type} crop")
        self.reasoning_trace.append(f"User provided facts: {', '.join(current_facts)}")
        
        rules = self.kb.get_rules_for_crop(crop_type)
        possible_diagnoses = {}
        
        # Pattern matching phase
        for rule in rules:
            matched_conditions = [cond for cond in rule['conditions'] if cond in current_facts]
            total_conditions = len(rule['conditions'])
            matched_count = len(matched_conditions)
            
            # Calculate match score
            if matched_count > 0:
                match_ratio = matched_count / total_conditions
                
                # Enhanced scoring: confidence * match_ratio * priority_weight
                priority_weight = 1.0 / rule.get('priority', 1)
                score = rule['confidence'] * match_ratio * priority_weight
                
                disease_id = rule['conclusion']
                
                # Conflict resolution: keep highest scoring rule per disease
                if disease_id not in possible_diagnoses or score > possible_diagnoses[disease_id]['score']:
                    self.fired_rules.append(rule)
                    
                    possible_diagnoses[disease_id] = {
                        'disease_id': disease_id,
                        'disease_info': self.kb.get_disease_info(disease_id),
                        'confidence': score,
                        'base_confidence': rule['confidence'],
                        'match_ratio': match_ratio,
                        'matched_symptoms': [s for s in matched_conditions if s in self.working_memory['symptoms']],
                        'matched_conditions': matched_conditions,
                        'total_conditions': total_conditions,
                        'rule_name': rule['name'],
                        'rule_description': rule.get('description', ''),
                        'score': score
                    }
                    
                    self.reasoning_trace.append(
                        f"Rule '{rule['name']}' matched: {matched_count}/{total_conditions} conditions "
                        f"(Score: {score:.2f})"
                    )
        
        # Apply heuristics for weather-related conditions
        self._apply_heuristics(possible_diagnoses)
        
        # Convert to list and sort by confidence score
        diagnosis_list = list(possible_diagnoses.values())
        diagnosis_list.sort(key=lambda x: x['score'], reverse=True)
        
        if diagnosis_list:
            self.reasoning_trace.append(
                f"Top diagnosis: {diagnosis_list[0]['disease_info']['name']} "
                f"with {diagnosis_list[0]['confidence']:.1%} confidence"
            )
        else:
            self.reasoning_trace.append("No matching diagnosis found")
        
        return diagnosis_list
    
    def _apply_heuristics(self, diagnoses):
        """Apply heuristics to adjust diagnosis confidence"""
        weather_conditions = self.working_memory.get('weather', [])
        heuristics = self.kb.get_heuristics()
        
        for heuristic in heuristics:
            if heuristic['condition'] in weather_conditions:
                for disease_id in heuristic['affected_diseases']:
                    if disease_id in diagnoses:
                        # Boost confidence by 5% for matching weather heuristics
                        boost = 0.05
                        diagnoses[disease_id]['confidence'] = min(
                            diagnoses[disease_id]['confidence'] + boost,
                            1.0
                        )
                        self.reasoning_trace.append(
                            f"Heuristic applied: {heuristic['hint']} "
                            f"(+{boost:.1%} to {diagnoses[disease_id]['disease_info']['name']})"
                        )
    
    def get_explanation(self, diagnosis):
        """Generate comprehensive explanation for the diagnosis"""
        explanation = {
            'fired_rules': self.fired_rules,
            'reasoning_path': self.reasoning_trace.copy(),
            'matched_facts': self.working_memory['symptoms'] + self.working_memory['weather'],
            'diagnosis_details': {
                'disease_name': diagnosis['disease_info']['name'],
                'confidence_score': f"{diagnosis['confidence']:.1%}",
                'matched_conditions': f"{len(diagnosis['matched_conditions'])}/{diagnosis['total_conditions']}",
                'rule_applied': diagnosis['rule_name'],
                'rule_description': diagnosis.get('rule_description', '')
            },
            'symptom_analysis': self._analyze_symptoms(diagnosis),
            'confidence_explanation': self._explain_confidence(diagnosis)
        }
        
        return explanation
    
    def _analyze_symptoms(self, diagnosis):
        """Analyze which symptoms contributed to the diagnosis"""
        all_symptoms = self.working_memory['symptoms']
        matched = diagnosis['matched_symptoms']
        unmatched = [s for s in all_symptoms if s not in matched]
        
        return {
            'total_symptoms': len(all_symptoms),
            'matched_symptoms': matched,
            'unmatched_symptoms': unmatched,
            'match_percentage': f"{len(matched)/len(all_symptoms)*100:.0f}%" if all_symptoms else "0%"
        }
    
    def _explain_confidence(self, diagnosis):
        """Explain how confidence score was calculated"""
        return (
            f"Confidence score of {diagnosis['confidence']:.1%} is based on:\n"
            f"- Base rule confidence: {diagnosis['base_confidence']:.1%}\n"
            f"- Symptom match ratio: {diagnosis['match_ratio']:.1%}\n"
            f"- Matched {len(diagnosis['matched_conditions'])} out of "
            f"{diagnosis['total_conditions']} required conditions"
        )
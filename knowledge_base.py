class KnowledgeBase:
    """
    Knowledge Base Component
    Contains all domain knowledge including:
    - Production rules (IF-THEN format)
    - Disease profiles
    - Heuristics and rules of thumb
    """
    def __init__(self):
        self.rules = self._initialize_rules()
        self.disease_profiles = self._initialize_disease_profiles()
        self.heuristics = self._initialize_heuristics()
    
    def _initialize_rules(self):
        """Initialize production rules using IF-THEN format"""
        return {
            'maize': [
                {
                    'name': 'Maize Streak Virus Rule',
                    'conditions': ['yellow_streaks', 'stunted_growth'],
                    'conclusion': 'maize_streak_virus',
                    'confidence': 0.95,
                    'priority': 1,
                    'description': 'IF leaves have yellow streaks AND plant is stunted THEN Maize Streak Virus'
                },
                {
                    'name': 'Maize Lethal Necrosis Rule',
                    'conditions': ['yellowing_leaves', 'dead_heart', 'stunted_growth'],
                    'conclusion': 'maize_lethal_necrosis',
                    'confidence': 0.9,
                    'priority': 1,
                    'description': 'IF leaves are yellowing AND dead heart present AND stunted growth THEN Maize Lethal Necrosis'
                },
                {
                    'name': 'Gray Leaf Spot Rule',
                    'conditions': ['gray_spots', 'lesions_on_leaves', 'humid_weather'],
                    'conclusion': 'gray_leaf_spot',
                    'confidence': 0.85,
                    'priority': 2,
                    'description': 'IF gray spots AND lesions on leaves AND humid weather THEN Gray Leaf Spot'
                },
                {
                    'name': 'Gray Leaf Spot Partial Rule',
                    'conditions': ['gray_spots', 'lesions_on_leaves'],
                    'conclusion': 'gray_leaf_spot',
                    'confidence': 0.7,
                    'priority': 3,
                    'description': 'IF gray spots AND lesions on leaves THEN possible Gray Leaf Spot'
                },
                {
                    'name': 'Maize Streak Virus Partial Rule',
                    'conditions': ['yellow_streaks'],
                    'conclusion': 'maize_streak_virus',
                    'confidence': 0.6,
                    'priority': 3,
                    'description': 'IF yellow streaks present THEN possible Maize Streak Virus'
                }
            ],
            'beans': [
                {
                    'name': 'Bean Rust Rule',
                    'conditions': ['orange_pustules', 'humid_weather'],
                    'conclusion': 'bean_rust',
                    'confidence': 0.95,
                    'priority': 1,
                    'description': 'IF orange-brown pustules AND humid weather THEN Bean Rust'
                },
                {
                    'name': 'Bean Rust Partial Rule',
                    'conditions': ['orange_pustules'],
                    'conclusion': 'bean_rust',
                    'confidence': 0.75,
                    'priority': 2,
                    'description': 'IF orange-brown pustules present THEN possible Bean Rust'
                },
                {
                    'name': 'Anthracnose Rule',
                    'conditions': ['brown_lesions', 'sunken_spots', 'wet_weather'],
                    'conclusion': 'anthracnose',
                    'confidence': 0.9,
                    'priority': 1,
                    'description': 'IF brown lesions AND sunken spots AND wet weather THEN Anthracnose'
                },
                {
                    'name': 'Anthracnose Partial Rule',
                    'conditions': ['brown_lesions', 'sunken_spots'],
                    'conclusion': 'anthracnose',
                    'confidence': 0.7,
                    'priority': 2,
                    'description': 'IF brown lesions AND sunken spots THEN possible Anthracnose'
                },
                {
                    'name': 'Angular Leaf Spot Rule',
                    'conditions': ['angular_spots', 'yellow_halo', 'humid_weather'],
                    'conclusion': 'angular_leaf_spot',
                    'confidence': 0.85,
                    'priority': 1,
                    'description': 'IF angular spots AND yellow halo AND humid weather THEN Angular Leaf Spot'
                },
                {
                    'name': 'Angular Leaf Spot Partial Rule',
                    'conditions': ['angular_spots', 'yellow_halo'],
                    'conclusion': 'angular_leaf_spot',
                    'confidence': 0.65,
                    'priority': 3,
                    'description': 'IF angular spots AND yellow halo THEN possible Angular Leaf Spot'
                }
            ]
        }
    
    def _initialize_disease_profiles(self):
        """Initialize comprehensive disease profiles with all information"""
        return {
            'maize_streak_virus': {
                'name': 'Maize Streak Virus (MSV)',
                'causes': 'Virus transmitted by leafhoppers (Cicadulina species)',
                'symptoms': [
                    'Yellow or white streaks on leaves parallel to veins',
                    'Stunted plant growth',
                    'Reduced yield and ear size',
                    'Symptoms worse in young plants'
                ],
                'treatment': (
                    '1. Control leafhoppers using approved insecticides\n'
                    '2. Remove and destroy severely infected plants\n'
                    '3. Early planting to avoid peak leafhopper activity\n'
                    '4. No direct cure - focus on vector control'
                ),
                'prevention': (
                    '1. Plant resistant or tolerant maize varieties\n'
                    '2. Practice crop rotation\n'
                    '3. Control weeds that harbor leafhoppers\n'
                    '4. Plant at optimal time to avoid leafhopper peak\n'
                    '5. Remove volunteer maize plants'
                ),
                'severity': 'High',
                'affected_stages': ['Seedling', 'Vegetative']
            },
            'maize_lethal_necrosis': {
                'name': 'Maize Lethal Necrosis (MLN)',
                'causes': 'Co-infection of Maize chlorotic mottle virus (MCMV) and Sugarcane mosaic virus or other potyviruses',
                'symptoms': [
                    'Yellowing of leaves starting from margins',
                    'Dead heart (death of growing point)',
                    'Severe stunting',
                    'Premature plant death',
                    'Poor or no ear formation'
                ],
                'treatment': (
                    '1. Remove and destroy all infected plants immediately\n'
                    '2. Control insect vectors (thrips, aphids, beetles)\n'
                    '3. Disinfect tools and equipment\n'
                    '4. No chemical cure available'
                ),
                'prevention': (
                    '1. Use certified disease-free seeds\n'
                    '2. Plant MLN-tolerant varieties\n'
                    '3. Practice strict field sanitation\n'
                    '4. Control insect vectors\n'
                    '5. Avoid planting near infected fields\n'
                    '6. Remove volunteer maize and alternative hosts'
                ),
                'severity': 'Very High',
                'affected_stages': ['All stages']
            },
            'gray_leaf_spot': {
                'name': 'Gray Leaf Spot (GLS)',
                'causes': 'Fungal infection by Cercospora zeae-maydis',
                'symptoms': [
                    'Gray to brown rectangular lesions on leaves',
                    'Lesions between leaf veins',
                    'Premature leaf death and drying',
                    'Reduced photosynthesis',
                    'Worse in humid conditions'
                ],
                'treatment': (
                    '1. Apply fungicides (triazoles, strobilurins) at first sign\n'
                    '2. Remove and destroy crop debris after harvest\n'
                    '3. Improve air circulation in field\n'
                    '4. Multiple applications may be needed'
                ),
                'prevention': (
                    '1. Plant resistant or tolerant hybrids\n'
                    '2. Practice crop rotation (2-3 years)\n'
                    '3. Deep plowing to bury infected debris\n'
                    '4. Avoid overhead irrigation\n'
                    '5. Ensure adequate plant spacing\n'
                    '6. Monitor fields regularly'
                ),
                'severity': 'Medium to High',
                'affected_stages': ['Vegetative', 'Reproductive']
            },
            'bean_rust': {
                'name': 'Bean Rust',
                'causes': 'Fungal infection by Uromyces appendiculatus',
                'symptoms': [
                    'Orange to brown pustules on leaves',
                    'Pustules primarily on lower leaf surface',
                    'Yellowing and premature leaf drop',
                    'Reduced pod formation',
                    'Defoliation in severe cases'
                ],
                'treatment': (
                    '1. Apply fungicides at first symptom appearance\n'
                    '2. Use sulfur-based or approved systemic fungicides\n'
                    '3. Remove heavily infected plants\n'
                    '4. Repeat applications every 7-14 days if needed'
                ),
                'prevention': (
                    '1. Use rust-resistant bean varieties\n'
                    '2. Avoid overhead irrigation\n'
                    '3. Improve field air circulation\n'
                    '4. Practice crop rotation\n'
                    '5. Remove crop debris after harvest\n'
                    '6. Plant in well-drained soil\n'
                    '7. Avoid working in wet fields'
                ),
                'severity': 'Medium',
                'affected_stages': ['Vegetative', 'Flowering', 'Podding']
            },
            'anthracnose': {
                'name': 'Bean Anthracnose',
                'causes': 'Fungal infection by Colletotrichum lindemuthianum',
                'symptoms': [
                    'Brown to black lesions on leaves',
                    'Sunken dark spots on pods',
                    'Reddish-brown cankers on stems',
                    'Seed discoloration',
                    'Worse after rain or irrigation'
                ],
                'treatment': (
                    '1. Apply copper-based fungicides\n'
                    '2. Remove and destroy infected plants and pods\n'
                    '3. Avoid overhead watering\n'
                    '4. Apply protective fungicides preventively'
                ),
                'prevention': (
                    '1. Use disease-free, certified seeds\n'
                    '2. Plant resistant varieties\n'
                    '3. Practice 2-3 year crop rotation\n'
                    '4. Avoid working in wet fields\n'
                    '5. Deep plow infected crop debris\n'
                    '6. Ensure good drainage\n'
                    '7. Space plants adequately for air flow'
                ),
                'severity': 'High',
                'affected_stages': ['All stages']
            },
            'angular_leaf_spot': {
                'name': 'Angular Leaf Spot',
                'causes': 'Bacterial infection by Pseudomonas syringae pv. phaseolicola',
                'symptoms': [
                    'Angular or irregular spots on leaves',
                    'Yellow halo around brown spots',
                    'Water-soaked lesions',
                    'Leaf yellowing and drop',
                    'Pod infection in severe cases'
                ],
                'treatment': (
                    '1. Apply copper-based bactericides\n'
                    '2. Remove infected plant parts\n'
                    '3. Avoid overhead irrigation\n'
                    '4. Improve drainage and air circulation'
                ),
                'prevention': (
                    '1. Use disease-free certified seeds\n'
                    '2. Plant resistant bean varieties\n'
                    '3. Practice crop rotation\n'
                    '4. Ensure good air circulation\n'
                    '5. Avoid working when plants are wet\n'
                    '6. Remove and destroy crop debris\n'
                    '7. Use drip irrigation instead of sprinklers'
                ),
                'severity': 'Medium',
                'affected_stages': ['Vegetative', 'Flowering']
            }
        }
    
    def _initialize_heuristics(self):
        """Initialize rules of thumb for disease diagnosis"""
        return [
            {
                'condition': 'wet_weather',
                'hint': 'Fungal and bacterial infections are more likely after rain',
                'affected_diseases': ['gray_leaf_spot', 'anthracnose', 'bean_rust', 'angular_leaf_spot']
            },
            {
                'condition': 'humid_weather',
                'hint': 'High humidity favors fungal disease development',
                'affected_diseases': ['gray_leaf_spot', 'bean_rust', 'angular_leaf_spot']
            },
            {
                'condition': 'dry_weather',
                'hint': 'Viral diseases may be more prominent in dry conditions',
                'affected_diseases': ['maize_streak_virus', 'maize_lethal_necrosis']
            },
            {
                'condition': 'hot_weather',
                'hint': 'High temperatures can stress plants and increase insect vector activity',
                'affected_diseases': ['maize_streak_virus', 'maize_lethal_necrosis']
            }
        ]
    
    def get_rules_for_crop(self, crop_type):
        """Retrieve all rules for a specific crop"""
        return self.rules.get(crop_type, [])
    
    def get_disease_info(self, disease_id):
        """Retrieve complete disease profile"""
        return self.disease_profiles.get(disease_id, {})
    
    def get_heuristics(self):
        """Retrieve diagnostic heuristics"""
        return getattr(self, 'heuristics', self._initialize_heuristics())
    
    def get_all_diseases(self):
        """Get list of all known diseases"""
        return list(self.disease_profiles.keys())
    
    def search_disease_by_symptom(self, symptom):
        """Find diseases that match a specific symptom"""
        matching_diseases = []
        for crop_type, rules in self.rules.items():
            for rule in rules:
                if symptom in rule['conditions']:
                    matching_diseases.append({
                        'disease': rule['conclusion'],
                        'crop': crop_type,
                        'rule': rule['name']
                    })
        return matching_diseases
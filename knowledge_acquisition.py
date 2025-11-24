"""
Knowledge Acquisition Module
Allows agricultural experts to update and manage the knowledge base
without requiring programming knowledge
"""

import json
from typing import Dict, List, Any

class KnowledgeAcquisitionModule:
    """
    Enables domain experts to:
    - Add new rules
    - Update disease profiles
    - Validate rule consistency
    - Test rules before deployment
    """
    
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.pending_rules = []
        self.validation_errors = []
    
    def add_rule(self, crop_type: str, rule_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add a new diagnostic rule
        
        Args:
            crop_type: 'maize' or 'beans'
            rule_data: Dictionary containing rule information
        
        Returns:
            Dictionary with success status and message
        """
        # Validate rule structure
        validation = self._validate_rule(crop_type, rule_data)
        
        if not validation['valid']:
            return {
                'success': False,
                'message': 'Rule validation failed',
                'errors': validation['errors']
            }
        
        # Check for conflicts with existing rules
        conflicts = self._check_rule_conflicts(crop_type, rule_data)
        
        if conflicts:
            return {
                'success': False,
                'message': 'Rule conflicts detected',
                'conflicts': conflicts
            }
        
        # Add rule to pending rules for testing
        self.pending_rules.append({
            'crop_type': crop_type,
            'rule': rule_data
        })
        
        return {
            'success': True,
            'message': 'Rule added to pending list. Please test before committing.',
            'rule_id': len(self.pending_rules) - 1
        }
    
    def _validate_rule(self, crop_type: str, rule_data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate rule structure and content"""
        errors = []
        
        # Check required fields
        required_fields = ['name', 'conditions', 'conclusion', 'confidence']
        for field in required_fields:
            if field not in rule_data:
                errors.append(f"Missing required field: {field}")
        
        # Validate crop type
        if crop_type not in ['maize', 'beans']:
            errors.append(f"Invalid crop type: {crop_type}. Must be 'maize' or 'beans'")
        
        # Validate confidence score
        if 'confidence' in rule_data:
            confidence = rule_data['confidence']
            if not isinstance(confidence, (int, float)) or not (0 <= confidence <= 1):
                errors.append("Confidence must be a number between 0 and 1")
        
        # Validate conditions
        if 'conditions' in rule_data:
            if not isinstance(rule_data['conditions'], list) or len(rule_data['conditions']) == 0:
                errors.append("Conditions must be a non-empty list")
        
        # Validate conclusion (disease must exist)
        if 'conclusion' in rule_data:
            if rule_data['conclusion'] not in self.kb.get_all_diseases():
                errors.append(f"Disease '{rule_data['conclusion']}' not found in knowledge base")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors
        }
    
    def _check_rule_conflicts(self, crop_type: str, new_rule: Dict[str, Any]) -> List[str]:
        """Check for conflicts with existing rules"""
        conflicts = []
        existing_rules = self.kb.get_rules_for_crop(crop_type)
        
        for rule in existing_rules:
            # Check for duplicate rule names
            if rule['name'] == new_rule['name']:
                conflicts.append(f"Rule name '{new_rule['name']}' already exists")
            
            # Check for identical conditions leading to different conclusions
            if (set(rule['conditions']) == set(new_rule['conditions']) and 
                rule['conclusion'] != new_rule['conclusion']):
                conflicts.append(
                    f"Conflicting diagnosis: Same conditions lead to both "
                    f"'{rule['conclusion']}' and '{new_rule['conclusion']}'"
                )
        
        return conflicts
    
    def add_disease_profile(self, disease_id: str, profile_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add a new disease profile to the knowledge base
        
        Args:
            disease_id: Unique identifier for the disease
            profile_data: Dictionary containing disease information
        
        Returns:
            Dictionary with success status and message
        """
        # Validate profile structure
        required_fields = ['name', 'causes', 'symptoms', 'treatment', 'prevention']
        errors = []
        
        for field in required_fields:
            if field not in profile_data:
                errors.append(f"Missing required field: {field}")
        
        if errors:
            return {
                'success': False,
                'message': 'Profile validation failed',
                'errors': errors
            }
        
        # Check if disease already exists
        if disease_id in self.kb.get_all_diseases():
            return {
                'success': False,
                'message': f"Disease '{disease_id}' already exists. Use update_disease_profile to modify."
            }
        
        # Add profile (in practice, this would update the database/file)
        return {
            'success': True,
            'message': f"Disease profile '{disease_id}' added successfully",
            'profile': profile_data
        }
    
    def test_rule(self, rule_id: int, test_symptoms: List[str], test_weather: List[str]) -> Dict[str, Any]:
        """
        Test a pending rule with sample symptoms
        
        Args:
            rule_id: ID of the pending rule
            test_symptoms: List of symptoms to test
            test_weather: List of weather conditions
        
        Returns:
            Dictionary with test results
        """
        if rule_id >= len(self.pending_rules):
            return {
                'success': False,
                'message': 'Invalid rule ID'
            }
        
        pending = self.pending_rules[rule_id]
        rule = pending['rule']
        
        # Check which conditions are met
        all_conditions = set(rule['conditions'])
        provided_facts = set(test_symptoms + test_weather)
        matched_conditions = all_conditions.intersection(provided_facts)
        
        would_fire = matched_conditions == all_conditions
        match_ratio = len(matched_conditions) / len(all_conditions)
        
        return {
            'success': True,
            'rule_name': rule['name'],
            'would_fire': would_fire,
            'matched_conditions': list(matched_conditions),
            'missing_conditions': list(all_conditions - matched_conditions),
            'match_ratio': f"{match_ratio:.1%}",
            'expected_diagnosis': rule['conclusion'] if would_fire else None
        }
    
    def export_rules_to_json(self, filename: str = 'rules_export.json') -> Dict[str, Any]:
        """Export all rules to JSON file for backup or sharing"""
        try:
            export_data = {
                'rules': self.kb.rules,
                'disease_profiles': self.kb.disease_profiles,
                'heuristics': self.kb.heuristics
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            return {
                'success': True,
                'message': f'Rules exported to {filename}'
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Export failed: {str(e)}'
            }
    
    def import_rules_from_json(self, filename: str) -> Dict[str, Any]:
        """Import rules from JSON file with validation"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                import_data = json.load(f)
            
            # Validate imported data structure
            if 'rules' not in import_data:
                return {
                    'success': False,
                    'message': 'Invalid file format: missing rules'
                }
            
            # Validate each rule
            validation_errors = []
            for crop_type, rules in import_data['rules'].items():
                for rule in rules:
                    validation = self._validate_rule(crop_type, rule)
                    if not validation['valid']:
                        validation_errors.extend(validation['errors'])
            
            if validation_errors:
                return {
                    'success': False,
                    'message': 'Validation failed',
                    'errors': validation_errors
                }
            
            return {
                'success': True,
                'message': 'Rules imported successfully. Review before applying.',
                'imported_data': import_data
            }
        except FileNotFoundError:
            return {
                'success': False,
                'message': f'File not found: {filename}'
            }
        except json.JSONDecodeError:
            return {
                'success': False,
                'message': 'Invalid JSON format'
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Import failed: {str(e)}'
            }
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get knowledge base statistics"""
        maize_rules = len(self.kb.rules.get('maize', []))
        beans_rules = len(self.kb.rules.get('beans', []))
        total_diseases = len(self.kb.get_all_diseases())
        
        return {
            'total_rules': maize_rules + beans_rules,
            'maize_rules': maize_rules,
            'beans_rules': beans_rules,
            'total_diseases': total_diseases,
            'pending_rules': len(self.pending_rules)
        }

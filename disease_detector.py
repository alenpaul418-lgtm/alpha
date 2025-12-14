"""
Disease Detector Module
Contains the core logic for detecting diseases based on user symptoms
"""

from disease_database import DISEASE_DATABASE


class DiseaseDetector:
    """
    A class to detect potential diseases based on provided symptoms
    """
    
    def __init__(self):
        self.database = DISEASE_DATABASE
    
    def detect_disease(self, user_symptoms):
        """
        Detect potential diseases based on user-provided symptoms
        
        Args:
            user_symptoms (list): List of symptoms provided by the user
            
        Returns:
            list: List of tuples containing (disease_name, match_percentage, disease_info)
                  sorted by match percentage in descending order
        """
        if not user_symptoms:
            return []
        
        # Normalize user symptoms (lowercase and strip whitespace)
        normalized_user_symptoms = [symptom.lower().strip() for symptom in user_symptoms]
        
        results = []
        
        for disease_name, disease_info in self.database.items():
            # Normalize disease symptoms
            disease_symptoms = [symptom.lower().strip() for symptom in disease_info["symptoms"]]
            
            # Count matching symptoms
            matching_symptoms = 0
            matched_list = []
            
            for user_symptom in normalized_user_symptoms:
                # Check for exact match or partial match
                for disease_symptom in disease_symptoms:
                    if user_symptom in disease_symptom or disease_symptom in user_symptom:
                        matching_symptoms += 1
                        matched_list.append(disease_symptom)
                        break
            
            # Calculate match percentage
            if matching_symptoms > 0:
                # Calculate based on how many of the disease's symptoms are matched
                match_percentage = (matching_symptoms / len(disease_symptoms)) * 100
                
                results.append({
                    "disease": disease_name,
                    "match_percentage": round(match_percentage, 2),
                    "matched_symptoms": matched_list,
                    "total_disease_symptoms": len(disease_symptoms),
                    "description": disease_info["description"],
                    "severity": disease_info["severity"],
                    "recommendations": disease_info["recommendations"]
                })
        
        # Sort by match percentage (descending)
        results.sort(key=lambda x: x["match_percentage"], reverse=True)
        
        return results
    
    def get_top_matches(self, user_symptoms, top_n=5):
        """
        Get top N disease matches
        
        Args:
            user_symptoms (list): List of symptoms provided by the user
            top_n (int): Number of top matches to return
            
        Returns:
            list: Top N disease matches
        """
        all_results = self.detect_disease(user_symptoms)
        return all_results[:top_n]
    
    def get_high_confidence_matches(self, user_symptoms, threshold=30.0):
        """
        Get diseases with match percentage above threshold
        
        Args:
            user_symptoms (list): List of symptoms provided by the user
            threshold (float): Minimum match percentage threshold
            
        Returns:
            list: Disease matches above threshold
        """
        all_results = self.detect_disease(user_symptoms)
        return [result for result in all_results if result["match_percentage"] >= threshold]
    
    def format_result(self, result):
        """
        Format a single result for display
        
        Args:
            result (dict): Disease detection result
            
        Returns:
            str: Formatted result string
        """
        output = []
        output.append(f"\n{'='*60}")
        output.append(f"Disease: {result['disease']}")
        output.append(f"Match Percentage: {result['match_percentage']}%")
        output.append(f"Severity: {result['severity'].upper()}")
        output.append(f"\nDescription: {result['description']}")
        output.append(f"\nMatched Symptoms ({len(result['matched_symptoms'])}):")
        for symptom in result['matched_symptoms']:
            output.append(f"  • {symptom}")
        output.append(f"\nRecommendations:")
        for i, rec in enumerate(result['recommendations'], 1):
            output.append(f"  {i}. {rec}")
        output.append(f"{'='*60}")
        
        return "\n".join(output)
    
    def format_all_results(self, results):
        """
        Format all results for display
        
        Args:
            results (list): List of disease detection results
            
        Returns:
            str: Formatted results string
        """
        if not results:
            return "\nNo matching diseases found for the provided symptoms."
        
        output = [f"\n{'#'*60}"]
        output.append(f"DISEASE DETECTION RESULTS - Found {len(results)} potential matches")
        output.append(f"{'#'*60}")
        
        for result in results:
            output.append(self.format_result(result))
        
        output.append("\n" + "="*60)
        output.append("IMPORTANT DISCLAIMER:")
        output.append("This is an AI-based preliminary assessment and NOT a medical diagnosis.")
        output.append("Please consult a healthcare professional for accurate diagnosis and treatment.")
        output.append("="*60 + "\n")
        
        return "\n".join(output)

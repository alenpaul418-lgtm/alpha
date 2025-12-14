#!/usr/bin/env python3
"""
Disease Detector CLI
Command-line interface for the disease detection system
"""

import sys
from disease_detector import DiseaseDetector
from disease_database import get_all_symptoms


def print_banner():
    """Print application banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║          HUMAN DISEASE DETECTOR SYSTEM                    ║
    ║          Symptom-Based Disease Identification             ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_disclaimer():
    """Print medical disclaimer"""
    disclaimer = """
    ⚠️  MEDICAL DISCLAIMER ⚠️
    This tool provides preliminary information based on symptoms.
    It is NOT a substitute for professional medical advice, diagnosis,
    or treatment. Always seek the advice of your physician or other
    qualified health provider with any questions you may have regarding
    a medical condition.
    """
    print(disclaimer)


def get_symptoms_from_user():
    """
    Get symptoms from user through interactive input
    
    Returns:
        list: List of symptoms entered by the user
    """
    print("\n" + "="*60)
    print("SYMPTOM INPUT")
    print("="*60)
    print("\nPlease enter your symptoms one by one.")
    print("Press Enter without typing anything when you're done.\n")
    
    symptoms = []
    symptom_number = 1
    
    while True:
        symptom = input(f"Symptom {symptom_number}: ").strip()
        
        if not symptom:
            if symptoms:
                break
            else:
                print("Please enter at least one symptom.")
                continue
        
        symptoms.append(symptom)
        symptom_number += 1
    
    return symptoms


def confirm_symptoms(symptoms):
    """
    Display entered symptoms and ask for confirmation
    
    Args:
        symptoms (list): List of symptoms to confirm
        
    Returns:
        bool: True if confirmed, False otherwise
    """
    print("\n" + "="*60)
    print("SYMPTOMS SUMMARY")
    print("="*60)
    print("\nYou have entered the following symptoms:")
    for i, symptom in enumerate(symptoms, 1):
        print(f"  {i}. {symptom}")
    
    print("\n" + "="*60)
    confirmation = input("\nIs this correct? (yes/no): ").strip().lower()
    return confirmation in ['yes', 'y']


def display_available_symptoms():
    """Display all available symptoms in the database"""
    all_symptoms = get_all_symptoms()
    print("\n" + "="*60)
    print("AVAILABLE SYMPTOMS IN DATABASE")
    print("="*60)
    print(f"\nTotal symptoms: {len(all_symptoms)}\n")
    
    # Display in columns
    symptoms_per_column = 3
    for i in range(0, len(all_symptoms), symptoms_per_column):
        row = all_symptoms[i:i+symptoms_per_column]
        for symptom in row:
            print(f"  • {symptom:<30}", end="")
        print()
    print("\n" + "="*60)


def interactive_mode():
    """Run the disease detector in interactive mode"""
    print_banner()
    print_disclaimer()
    
    detector = DiseaseDetector()
    
    while True:
        print("\n" + "="*60)
        print("MAIN MENU")
        print("="*60)
        print("1. Detect disease from symptoms")
        print("2. View available symptoms")
        print("3. Exit")
        print("="*60)
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            # Get symptoms from user
            symptoms = get_symptoms_from_user()
            
            # Confirm symptoms
            if not confirm_symptoms(symptoms):
                print("\nLet's try again...\n")
                continue
            
            # Detect diseases
            print("\n🔍 Analyzing symptoms...\n")
            results = detector.get_top_matches(symptoms, top_n=5)
            
            if results:
                print(detector.format_all_results(results))
            else:
                print("\n" + "="*60)
                print("NO MATCHES FOUND")
                print("="*60)
                print("\nNo diseases matched your symptoms.")
                print("This could mean:")
                print("  • Your symptoms might be too general")
                print("  • The condition might not be in our database")
                print("  • You may want to rephrase your symptoms")
                print("\nPlease consult a healthcare professional for proper diagnosis.")
                print("="*60 + "\n")
            
            # Ask if user wants to continue
            continue_input = input("\nWould you like to check more symptoms? (yes/no): ").strip().lower()
            if continue_input not in ['yes', 'y']:
                break
        
        elif choice == '2':
            display_available_symptoms()
            input("\nPress Enter to continue...")
        
        elif choice == '3':
            print("\n👋 Thank you for using Disease Detector System!")
            print("Stay healthy and consult a doctor when needed.\n")
            break
        
        else:
            print("\n❌ Invalid choice. Please enter 1, 2, or 3.")


def command_line_mode(symptoms):
    """
    Run disease detector with command-line arguments
    
    Args:
        symptoms (list): List of symptoms from command line
    """
    print_banner()
    
    detector = DiseaseDetector()
    
    print("\nSymptoms provided:")
    for i, symptom in enumerate(symptoms, 1):
        print(f"  {i}. {symptom}")
    
    print("\n🔍 Analyzing symptoms...\n")
    results = detector.get_top_matches(symptoms, top_n=5)
    
    if results:
        print(detector.format_all_results(results))
    else:
        print("\nNo matching diseases found for the provided symptoms.")
        print("Please consult a healthcare professional for proper diagnosis.\n")


def print_usage():
    """Print usage information"""
    usage = """
    Usage:
    
    Interactive mode:
        python cli.py
        python cli.py -i
        python cli.py --interactive
    
    Command-line mode:
        python cli.py symptom1 symptom2 symptom3 ...
        
    Examples:
        python cli.py
        python cli.py fever cough headache
        python cli.py "sore throat" "runny nose" fatigue
    
    Options:
        -h, --help         Show this help message
        -i, --interactive  Run in interactive mode (default)
        -s, --symptoms     View all available symptoms
    """
    print(usage)


def main():
    """Main entry point"""
    args = sys.argv[1:]
    
    # No arguments - run interactive mode
    if not args:
        interactive_mode()
        return
    
    # Check for help flag
    if '-h' in args or '--help' in args:
        print_usage()
        return
    
    # Check for symptoms list flag
    if '-s' in args or '--symptoms' in args:
        display_available_symptoms()
        return
    
    # Check for interactive flag
    if '-i' in args or '--interactive' in args:
        interactive_mode()
        return
    
    # Command-line mode with symptoms
    command_line_mode(args)


if __name__ == "__main__":
    main()

import os
import pandas as pd
from pypdf import PdfReader
from docx import Document
import re
from collections import Counter
import matplotlib.pyplot as plt

class DocumentClassifier:
    def __init__(self):
        # Define keywords for each classification level
        self.sensitive_keywords = [
            'social security', 'ssn', 'credit card', 'bank account', 'password',
            'confidential', 'classified', 'restricted', 'private', 'secret',
            'personal data', 'medical record', 'financial information'
        ]
        
        self.internal_keywords = [
            'internal', 'employee', 'staff', 'meeting', 'project', 'budget',
            'strategy', 'planning', 'team', 'department', 'company only'
        ]
        
        self.public_keywords = [
            'public', 'press release', 'announcement', 'general', 'open',
            'marketing', 'news', 'blog', 'website'
        ]

    def extract_text_from_pdf(self, file_path):
        """Extract text content from PDF files"""
        try:
            with open(file_path, 'rb') as file:
                reader = PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text()
                return text.lower()
        except:
            return ""

    def extract_text_from_docx(self, file_path):
        """Extract text content from Word documents"""
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.lower()
        except:
            return ""

    def extract_text_from_txt(self, file_path):
        """Extract text content from text files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read().lower()
        except:
            return ""

    def classify_document(self, file_path):
        """Classify document based on content analysis"""
        file_ext = os.path.splitext(file_path)[1].lower()
        
        # Extract text based on file type
        if file_ext == '.pdf':
            text = self.extract_text_from_pdf(file_path)
        elif file_ext in ['.docx', '.doc']:
            text = self.extract_text_from_docx(file_path)
        elif file_ext == '.txt':
            text = self.extract_text_from_txt(file_path)
        else:
            return "Unknown", "Unsupported file type"

        if not text:
            return "Unknown", "Could not extract text"

        # Count keyword matches
        sensitive_count = sum(1 for keyword in self.sensitive_keywords if keyword in text)
        internal_count = sum(1 for keyword in self.internal_keywords if keyword in text)
        public_count = sum(1 for keyword in self.public_keywords if keyword in text)

        # Classification logic
        if sensitive_count > 0:
            confidence = min(90, 60 + sensitive_count * 10)
            return "Sensitive", f"Found {sensitive_count} sensitive keywords"
        elif internal_count > 0:
            confidence = min(80, 50 + internal_count * 10)
            return "Internal", f"Found {internal_count} internal keywords"
        elif public_count > 0:
            confidence = min(70, 40 + public_count * 10)
            return "Public", f"Found {public_count} public keywords"
        else:
            return "Internal", "Default classification - no specific keywords found"

    def process_folder(self, folder_path):
        """Process all documents in a folder"""
        results = []
        supported_extensions = ['.pdf', '.docx', '.doc', '.txt']
        
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            
            if os.path.isfile(file_path):
                file_ext = os.path.splitext(filename)[1].lower()
                
                if file_ext in supported_extensions:
                    classification, reason = self.classify_document(file_path)
                    
                    results.append({
                        'filename': filename,
                        'file_type': file_ext,
                        'classification': classification,
                        'reason': reason,
                        'file_path': file_path
                    })
                    
                    print(f"Processed: {filename} -> {classification}")
        
        return results

    def save_results(self, results, output_file='classification_results.csv'):
        """Save classification results to CSV"""
        df = pd.DataFrame(results)
        df.to_csv(output_file, index=False)
        print(f"Results saved to {output_file}")
        return df

    def generate_report(self, df):
        """Generate visual report of classification results"""
        # Count classifications
        classification_counts = df['classification'].value_counts()
        
        # Create pie chart
        plt.figure(figsize=(10, 6))
        
        plt.subplot(1, 2, 1)
        plt.pie(classification_counts.values, labels=classification_counts.index, autopct='%1.1f%%')
        plt.title('Document Classification Distribution')
        
        # Create bar chart
        plt.subplot(1, 2, 2)
        plt.bar(classification_counts.index, classification_counts.values)
        plt.title('Number of Documents by Classification')
        plt.ylabel('Number of Documents')
        
        plt.tight_layout()
        plt.savefig('classification_report.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"\nClassification Summary:")
        print(f"Total documents processed: {len(df)}")
        for classification, count in classification_counts.items():
            print(f"{classification}: {count} documents ({count/len(df)*100:.1f}%)")


# Main execution
if __name__ == "__main__":
    # Initialize classifier
    classifier = DocumentClassifier()
    
    # Set your documents folder path here
    documents_folder = "documents"  # Change this to your folder path
    
    # Process documents
    print("Starting document classification...")
    results = classifier.process_folder(documents_folder)
    
    if results:
        # Save results
        df = classifier.save_results(results)
        
        # Generate report
        classifier.generate_report(df)
        
        print("\nClassification completed successfully!")
    else:
        print("No supported documents found in the folder.")
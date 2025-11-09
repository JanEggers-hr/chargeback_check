#!/usr/bin/env python3
"""
Script to extract comma-separated URLs from a PDF and export as CSV
"""

import sys
import re
import csv
import pdfplumber

def extract_urls_from_pdf(pdf_path):
    """
    Extract URLs from a PDF file
    """
    urls = set()  # Use set to avoid duplicates
    
    try:
        # Read the PDF using pdfplumber
        with pdfplumber.open(pdf_path) as pdf:
            # Extract text from all pages
            full_text = ""
            for page in pdf.pages:
                if page.extract_text():
                    full_text += page.extract_text()
        
        # Regular expression to match URLs
        # This pattern matches most common URL formats
        # Harte Trennung 
        full_text = full_text[120:]
        
    
        # Find all URLs in the text
        found_urls = re.findall(r'\b\w+\.com\b', full_text)

        
        # Add URLs to the set
        for url in found_urls:
            urls.add(url)
            
        print(f"Found {len(urls)} unique URLs")
        return list(urls)
        
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return []

def export_urls_to_csv(urls, csv_path):
    """
    Export URLs to a CSV file
    """
    try:
        with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['URL'])  # Header row
            for url in urls:
                writer.writerow([url])
        print(f"Exported {len(urls)} URLs to {csv_path}")
        return True
    except Exception as e:
        print(f"Error writing CSV: {e}")
        return False

def main():
    if len(sys.argv) != 3:
        print("Usage: python extract_urls_from_pdf.py <input_pdf_path> <output_csv_path>")
        print("Example: python extract_urls_from_pdf.py input.pdf output.csv")
        input_pdf = input("Enter the path to the PDF file: ")
        output_csv = input("Enter the path to the output CSV file: ")
    else:
        input_pdf = sys.argv[1]
        output_csv = sys.argv[2]
    
    print(f"Extracting URLs from {input_pdf}")
    
    # Extract URLs
    urls = extract_urls_from_pdf(input_pdf)
    
    if urls:
        # Export to CSV
        success = export_urls_to_csv(urls, output_csv)
        if success:
            print("Done!")
        else:
            print("Failed to export URLs to CSV")
    else:
        print("No URLs found or error occurred")

if __name__ == "__main__":
    main()

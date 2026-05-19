import os
import sys
from pdf2image import convert_from_path
from pdf2image.exceptions import PDFPageCountError

# Update this path to where you installed poppler
POPPLER_PATH = r"C:\Program Files\poppler-23.11.0\Library\bin"  # Default path, can be changed

def convert_pdf_to_jpg(pdf_folder):
    print(f"Starting conversion process in folder: {pdf_folder}")
    
    # Verify poppler path exists
    if not os.path.exists(POPPLER_PATH):
        print(f"Error: Poppler path not found at {POPPLER_PATH}")
        print("Please install poppler and update the POPPLER_PATH in the script")
        return
from pdf2image import convert_from_path

# Update this path to where you installed poppler
POPPLER_PATH = r"C:\Program Files\poppler-25.07.0\Library\bin"  # Update this path

def convert_pdf_to_jpg(pdf_folder):
    # Create output directory if it doesn't exist
    if not os.path.exists('converted_images'):
        os.makedirs('converted_images')
    
    # Get all PDF files in the folder
    try:
        pdf_files = [f for f in os.listdir(pdf_folder) if f.endswith('.pdf')]
        print(f"Found {len(pdf_files)} PDF files")
    except Exception as e:
        print(f"Error accessing folder {pdf_folder}: {str(e)}")
        return
    
    for pdf_file in pdf_files:
        print(f"\nProcessing: {pdf_file}")
        # Get the filename without extension
        filename_without_ext = os.path.splitext(pdf_file)[0]
        
        # Create a folder for this PDF's images
        output_folder = os.path.join('converted_images', filename_without_ext)
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
        
        try:
            print(f"Converting {pdf_file} to images...")
            # Convert PDF to images with 600 DPI
            images = convert_from_path(
                os.path.join(pdf_folder, pdf_file),
                dpi=600,
                fmt='jpeg',
                poppler_path=POPPLER_PATH
            )
            print(f"Successfully converted {pdf_file} to {len(images)} images")
        except Exception as e:
            print(f"Error converting {pdf_file}: {str(e)}")
            continue
        
        # Save images (first page as face, second page as back)
        for i, image in enumerate(images):
            if i == 0:
                image.save(os.path.join(output_folder, f'{filename_without_ext}_face.jpg'), 'JPEG')
            elif i == 1:
                image.save(os.path.join(output_folder, f'{filename_without_ext}_back.jpg'), 'JPEG')

if __name__ == "__main__":
    try:
        # Get the current directory (where the script is located)
        current_dir = os.path.dirname(os.path.abspath(__file__))
        print(f"\nScript location: {current_dir}")
        
        # Create output directory if it doesn't exist
        output_dir = os.path.join(current_dir, 'converted_images')
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"Created output directory: {output_dir}")
        
        convert_pdf_to_jpg(current_dir)
        print("\nConversion process completed!")
    except Exception as e:
        print(f"\nError running the script: {str(e)}")
        sys.exit(1)

from PIL import Image
import os

def convert_to_webp(source_path):
    """Convert an image to WebP format and delete the original."""
    try:
        # Create output filename in the same directory
        output_path = os.path.splitext(source_path)[0] + '.webp'
        
        image = Image.open(source_path)
        # Convert RGBA to RGB if image has alpha channel
        if image.mode in ('RGBA', 'LA'):
            background = Image.new('RGB', image.size, (255, 255, 255))
            background.paste(image, mask=image.getchannel('A'))
            image = background
        image.save(output_path, 'WEBP', quality=80)
        
        # Close the image before deleting the original file
        image.close()
        
        # Delete the original file
        os.remove(source_path)
        print(f"Converted and replaced: {source_path} -> {output_path}")
    except Exception as e:
        print(f"Error converting {source_path}: {str(e)}")

def main():
    # Get current directory
    current_dir = os.getcwd()
    
    # Supported formats
    formats = ('.jpg', '.jpeg', '.png')
    
    # Counter for converted files
    converted = 0
    
    # Process all files in current directory
    for filename in os.listdir(current_dir):
        if filename.lower().endswith(formats):
            # Convert the image and delete original
            convert_to_webp(filename)
            converted += 1
    
    print(f"\nConversion complete! {converted} images converted to WebP format.")
    print("All images have been converted and originals deleted.")

if __name__ == "__main__":
    main()

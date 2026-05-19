#!/usr/bin/env python3
"""
Image Size Reducer Script
Reduces image file sizes from MBs to KBs while maintaining quality.
Supports batch processing of folders with preserved directory structure.
"""

import os
import sys
import argparse
import shutil
from pathlib import Path
from typing import Optional, List, Tuple
from PIL import Image
import pillow_heif

# Register HEIF opener for Apple image formats
pillow_heif.register_heif_opener()

# Supported image formats
SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.webp', '.heic', '.heif', '.bmp', '.tiff', '.tif'}

# Default paths
DEFAULT_INPUT_DIR = Path('IMGs2reduce')
DEFAULT_OUTPUT_DIR = Path('resultedIMGs')


def get_image_files(input_path: Path) -> List[Path]:
    """
    Get all image files from a path (file or directory).
    
    Args:
        input_path: Path to file or directory
        
    Returns:
        List of image file paths
    """
    input_path = input_path.resolve()
    
    if input_path.is_file():
        if input_path.suffix.lower() in SUPPORTED_FORMATS:
            return [input_path]
        else:
            print(f"Warning: {input_path} is not a supported image format")
            return []
    
    image_files = []
    for root, _, files in os.walk(input_path):
        for file in files:
            file_path = Path(root) / file
            if file_path.suffix.lower() in SUPPORTED_FORMATS:
                image_files.append(file_path)
    
    return sorted(image_files)


def get_relative_path(file_path: Path, base_path: Path) -> Path:
    """
    Get the relative path of a file from a base directory.
    
    Args:
        file_path: Full path to the file
        base_path: Base directory path
        
    Returns:
        Relative path from base directory
    """
    try:
        return file_path.relative_to(base_path)
    except ValueError:
        return file_path.name


def reduce_image(
    input_path: Path,
    output_path: Path,
    quality: int = 85,
    max_width: Optional[int] = None,
    max_height: Optional[int] = None,
    scale_factor: Optional[float] = None,
    output_format: Optional[str] = None,
    optimize: bool = True,
    progressive: bool = True
) -> Tuple[bool, str]:
    """
    Reduce the size of an image.
    
    Args:
        input_path: Path to input image
        output_path: Path to save reduced image
        quality: JPEG/WebP quality (1-100)
        max_width: Maximum width (will resize if larger)
        max_height: Maximum height (will resize if larger)
        scale_factor: Scale factor for resizing (0.1-1.0)
        output_format: Output format (jpg, png, webp). None keeps original.
        optimize: Enable PNG optimization
        progressive: Save as progressive JPEG
        
    Returns:
        Tuple of (success, message)
    """
    try:
        # Open image
        img = Image.open(input_path)
        
        # Handle different image modes
        if img.mode in ('RGBA', 'P'):
            if output_format and output_format.lower() in ['jpg', 'jpeg']:
                # Convert to RGB for JPEG
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if 'A' in img.mode else None)
                img = background
            elif img.mode == 'P':
                img = img.convert('RGBA' if 'A' in img.mode else 'RGB')
        elif img.mode not in ('RGB', 'L'):
            img = img.convert('RGB')
        
        original_size = img.size
        new_size = img.size
        
        # Apply scale factor if provided
        if scale_factor and 0 < scale_factor < 1:
            new_size = (
                int(img.size[0] * scale_factor),
                int(img.size[1] * scale_factor)
            )
        # Apply max dimensions
        elif max_width or max_height:
            width, height = img.size
            ratio = 1.0
            
            if max_width and width > max_width:
                ratio = min(ratio, max_width / width)
            if max_height and height > max_height:
                ratio = min(ratio, max_height / height)
            
            if ratio < 1:
                new_size = (int(width * ratio), int(height * ratio))
        
        # Resize if needed
        if new_size != original_size:
            img = img.resize(new_size, Image.Resampling.LANCZOS)
        
        # Determine output format
        if output_format:
            fmt = output_format.lower()
        else:
            fmt = input_path.suffix.lower().lstrip('.')
            if fmt == 'jpeg':
                fmt = 'jpg'
            elif fmt in ['heic', 'heif']:
                fmt = 'jpg'  # Convert HEIC to JPG by default
        
        # Set output path extension
        output_path = output_path.with_suffix(f'.{fmt}')
        
        # Create output directory
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Save with appropriate settings
        save_kwargs = {}
        
        if fmt in ['jpg', 'jpeg']:
            save_kwargs['quality'] = quality
            save_kwargs['optimize'] = optimize
            if progressive:
                save_kwargs['progressive'] = True
        elif fmt == 'png':
            save_kwargs['optimize'] = optimize
        elif fmt == 'webp':
            save_kwargs['quality'] = quality
        
        img.save(output_path, **save_kwargs)
        
        # Calculate size reduction
        original_bytes = input_path.stat().st_size
        new_bytes = output_path.stat().st_size
        reduction = (1 - new_bytes / original_bytes) * 100
        
        return True, f"Reduced {original_bytes/1024:.1f}KB -> {new_bytes/1024:.1f}KB ({reduction:.1f}% reduction)"
    
    except Exception as e:
        return False, f"Error processing {input_path}: {str(e)}"


def process_images(
    input_path: Path,
    output_dir: Path,
    quality: int = 85,
    max_width: Optional[int] = None,
    max_height: Optional[int] = None,
    scale_factor: Optional[float] = None,
    output_format: Optional[str] = None,
    optimize: bool = True,
    keep_original: bool = True,
    progressive: bool = True,
    verbose: bool = True
) -> Tuple[int, int]:
    """
    Process all images in a path.
    
    Args:
        input_path: Input file or directory
        output_dir: Output directory
        quality: Output quality (1-100)
        max_width: Maximum width
        max_height: Maximum height
        scale_factor: Scale factor (0.1-1.0)
        output_format: Output format
        optimize: Optimize images
        keep_original: Keep original files
        progressive: Use progressive JPEG
        verbose: Print progress
        
    Returns:
        Tuple of (successful_count, failed_count)
    """
    input_path = input_path.resolve()
    output_dir = output_dir.resolve()
    
    # Get all image files
    image_files = get_image_files(input_path)
    
    if not image_files:
        print("No image files found!")
        return 0, 0
    
    print(f"Found {len(image_files)} image(s) to process")
    
    # Determine base path for relative paths
    if input_path.is_file():
        base_path = input_path.parent
    else:
        base_path = input_path
    
    successful = 0
    failed = 0
    
    for i, img_path in enumerate(image_files, 1):
        # Get relative path
        rel_path = get_relative_path(img_path, base_path)
        output_path = output_dir / rel_path
        
        if verbose:
            print(f"\n[{i}/{len(image_files)}] Processing: {rel_path}")
        
        success, message = reduce_image(
            img_path,
            output_path,
            quality=quality,
            max_width=max_width,
            max_height=max_height,
            scale_factor=scale_factor,
            output_format=output_format,
            optimize=optimize,
            progressive=progressive
        )
        
        if verbose:
            print(f"  {message}")
        
        if success:
            successful += 1
            # Delete original if requested
            if not keep_original:
                try:
                    img_path.unlink()
                    if verbose:
                        print(f"  Deleted original: {img_path}")
                except Exception as e:
                    print(f"  Warning: Could not delete {img_path}: {e}")
        else:
            failed += 1
    
    return successful, failed


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Reduce image file sizes while maintaining quality.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                                    # Process all images in default input folder
  %(prog)s -i photo.jpg                       # Process single image
  %(prog)s -i photos_folder -q 75             # Process folder with 75%% quality
  %(prog)s -i photos --scale 0.5              # Scale images to 50%% size
  %(prog)s -i photos --max-width 1920         # Resize to max width 1920px
  %(prog)s -i photos -f webp -q 80            # Convert to WebP at 80%% quality
  %(prog)s -i photos --delete-original        # Delete originals after processing
        """
    )
    
    parser.add_argument(
        '-i', '--input',
        type=str,
        default=str(DEFAULT_INPUT_DIR),
        help=f'Input file or directory (default: {DEFAULT_INPUT_DIR})'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        default=str(DEFAULT_OUTPUT_DIR),
        help=f'Output directory (default: {DEFAULT_OUTPUT_DIR})'
    )
    
    parser.add_argument(
        '-q', '--quality',
        type=int,
        default=85,
        choices=range(1, 101),
        metavar='1-100',
        help='Output quality for JPEG/WebP (default: 85)'
    )
    
    parser.add_argument(
        '--scale',
        type=float,
        default=None,
        help='Scale factor for resizing (0.1-1.0, e.g., 0.5 for 50%%)'
    )
    
    parser.add_argument(
        '--max-width',
        type=int,
        default=None,
        help='Maximum width in pixels (images will be resized if larger)'
    )
    
    parser.add_argument(
        '--max-height',
        type=int,
        default=None,
        help='Maximum height in pixels (images will be resized if larger)'
    )
    
    parser.add_argument(
        '-f', '--format',
        type=str,
        choices=['jpg', 'jpeg', 'png', 'webp'],
        default=None,
        help='Output format (default: same as input, HEIC -> JPG)'
    )
    
    parser.add_argument(
        '--no-optimize',
        action='store_true',
        help='Disable image optimization'
    )
    
    parser.add_argument(
        '--no-progressive',
        action='store_true',
        help='Disable progressive JPEG encoding'
    )
    
    parser.add_argument(
        '--delete-original',
        action='store_true',
        help='Delete original files after successful processing'
    )
    
    parser.add_argument(
            '-s', '--quiet',
            action='store_true',
            help='Suppress progress output'
        )
    
    args = parser.parse_args()
    
    # Convert paths
    input_path = Path(args.input)
    output_dir = Path(args.output)
    
    # Check if input exists
    if not input_path.exists():
        # Check if it's relative to script location
        script_dir = Path(__file__).parent
        input_path = script_dir / args.input
        output_dir = script_dir / args.output
        
        if not input_path.exists():
            print(f"Error: Input path does not exist: {args.input}")
            sys.exit(1)
    
    print("=" * 60)
    print("Image Size Reducer")
    print("=" * 60)
    print(f"Input: {input_path}")
    print(f"Output: {output_dir}")
    print(f"Quality: {args.quality}")
    if args.scale:
        print(f"Scale: {args.scale * 100:.0f}%%")
    if args.max_width:
        print(f"Max Width: {args.max_width}px")
    if args.max_height:
        print(f"Max Height: {args.max_height}px")
    if args.format:
        print(f"Output Format: {args.format}")
    print(f"Optimize: {not args.no_optimize}")
    print(f"Progressive: {not args.no_progressive}")
    print(f"Keep Original: {not args.delete_original}")
    print("=" * 60)
    
    # Process images
    successful, failed = process_images(
        input_path=input_path,
        output_dir=output_dir,
        quality=args.quality,
        max_width=args.max_width,
        max_height=args.max_height,
        scale_factor=args.scale,
        output_format=args.format,
        optimize=not args.no_optimize,
        keep_original=not args.delete_original,
        progressive=not args.no_progressive,
        verbose=not args.quiet
    )
    
    # Summary
    print("\n" + "=" * 60)
    print("Processing Complete!")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print("=" * 60)
    
    if failed > 0:
        sys.exit(1)


if __name__ == '__main__':
    main()
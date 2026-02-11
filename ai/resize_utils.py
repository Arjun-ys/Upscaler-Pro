"""
Image Resize Utilities Module
==============================
This module handles resolution presets (5K, 6K, 7K, 8K) and image resizing
with aspect ratio preservation using high-quality Lanczos resampling.
"""

from PIL import Image


# Resolution Presets Dictionary
# These are industry-standard ultra-high resolutions
RESOLUTION_PRESETS = {
    '5K': (5120, 2880),   # 5K UHD - 14.7 megapixels
    '6K': (6144, 3160),   # 6K - 19.4 megapixels
    '7K': (7168, 4032),   # 7K - 28.9 megapixels
    '8K': (7680, 4320),   # 8K UHD - 33.2 megapixels
}


def get_preset_resolution(preset_name):
    """
    Get width and height for a given resolution preset.
    
    Args:
        preset_name (str): Name of the preset ('5K', '6K', '7K', '8K')
    
    Returns:
        tuple: (width, height) or None if preset not found
    """
    return RESOLUTION_PRESETS.get(preset_name)


def resize_image_with_aspect_ratio(image_pil, target_width, target_height, maintain_aspect=True):
    """
    Resize image to target dimensions using high-quality Lanczos resampling.
    
    Args:
        image_pil (PIL.Image): Input PIL Image
        target_width (int): Target width in pixels
        target_height (int): Target height in pixels
        maintain_aspect (bool): If True, maintain aspect ratio (fit within target)
    
    Returns:
        PIL.Image: Resized image
    """
    try:
        original_width, original_height = image_pil.size
        
        if maintain_aspect:
            # Calculate aspect ratios
            original_aspect = original_width / original_height
            target_aspect = target_width / target_height
            
            # Determine resize dimensions to fit within target while maintaining aspect
            if original_aspect > target_aspect:
                # Image is wider - fit to width
                new_width = target_width
                new_height = int(target_width / original_aspect)
            else:
                # Image is taller - fit to height
                new_height = target_height
                new_width = int(target_height * original_aspect)
        else:
            # Exact resize without maintaining aspect ratio
            new_width = target_width
            new_height = target_height
        
        # Resize using Lanczos resampling (highest quality)
        # Lanczos is a high-quality downsampling filter that prevents aliasing
        resized_image = image_pil.resize(
            (new_width, new_height),
            Image.Resampling.LANCZOS
        )
        
        print(f"✓ Resized from {original_width}×{original_height} to {new_width}×{new_height}")
        return resized_image
        
    except Exception as e:
        print(f"✗ Error resizing image: {str(e)}")
        return image_pil  # Return original if resize fails


def resize_to_preset(image_pil, preset_name, maintain_aspect=True):
    """
    Resize image to a preset resolution (5K, 6K, 7K, 8K).
    
    Args:
        image_pil (PIL.Image): Input PIL Image
        preset_name (str): Preset resolution name
        maintain_aspect (bool): Maintain aspect ratio
    
    Returns:
        PIL.Image: Resized image or None if preset not found
    """
    resolution = get_preset_resolution(preset_name)
    
    if resolution is None:
        print(f"✗ Unknown preset: {preset_name}")
        return None
    
    target_width, target_height = resolution
    print(f"📐 Resizing to {preset_name} ({target_width}×{target_height})")
    
    return resize_image_with_aspect_ratio(
        image_pil,
        target_width,
        target_height,
        maintain_aspect
    )


def calculate_output_dimensions(original_width, original_height, scale_factor):
    """
    Calculate output dimensions after AI upscaling.
    
    Args:
        original_width (int): Original image width
        original_height (int): Original image height
        scale_factor (int): AI upscaling factor (typically 4)
    
    Returns:
        tuple: (new_width, new_height)
    """
    return (original_width * scale_factor, original_height * scale_factor)


def validate_dimensions(width, height, max_dimension=10000):
    """
    Validate image dimensions to prevent memory issues.
    
    Args:
        width (int): Image width
        height (int): Image height
        max_dimension (int): Maximum allowed dimension
    
    Returns:
        bool: True if dimensions are valid
    """
    if width <= 0 or height <= 0:
        return False
    
    if width > max_dimension or height > max_dimension:
        return False
    
    # Check total pixel count (prevent excessive memory usage)
    max_pixels = 100_000_000  # 100 megapixels
    if width * height > max_pixels:
        return False
    
    return True


def get_image_info(image_pil):
    """
    Get detailed information about an image.
    
    Args:
        image_pil (PIL.Image): PIL Image object
    
    Returns:
        dict: Image information (width, height, mode, format, size_mb)
    """
    width, height = image_pil.size
    mode = image_pil.mode
    format_type = image_pil.format if image_pil.format else "Unknown"
    
    # Estimate file size in memory (rough approximation)
    bytes_per_pixel = len(mode)  # RGB=3, RGBA=4, L=1
    size_bytes = width * height * bytes_per_pixel
    size_mb = size_bytes / (1024 * 1024)
    
    return {
        'width': width,
        'height': height,
        'mode': mode,
        'format': format_type,
        'size_mb': round(size_mb, 2),
        'megapixels': round((width * height) / 1_000_000, 2)
    }


# List all available preset names
def get_available_presets():
    """
    Get list of all available resolution preset names.
    
    Returns:
        list: List of preset names
    """
    return list(RESOLUTION_PRESETS.keys())

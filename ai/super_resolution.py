"""
AI Super Resolution Module
===========================
This module handles the Real-ESRGAN AI model for image enhancement.
It loads the pretrained model and provides CPU-safe inference.

Real-ESRGAN: Enhanced Super-Resolution GAN for realistic texture generation
"""

import os
import cv2
import numpy as np
from PIL import Image
from basicsr.archs.rrdbnet_arch import RRDBNet
from realesrgan import RealESRGANer
import torch
import urllib.request
from pathlib import Path


class SuperResolutionModel:
    """
    Wrapper class for Real-ESRGAN model with CPU support.
    Handles model loading, inference, and image enhancement.
    """
    
    def __init__(self, model_path='models', device='cpu'):
        """
        Initialize the Real-ESRGAN model.
        
        Args:
            model_path (str): Directory where model weights are stored
            device (str): 'cpu' or 'cuda' - force CPU for compatibility
        """
        self.model_path = model_path
        # Auto-detect GPU if available
        if device == 'cpu' and torch.cuda.is_available():
            self.device = 'cuda'
            print(f"🎮 GPU detected! Using: {torch.cuda.get_device_name(0)}")
        else:
            self.device = device
        self.upsampler = None
        
        # Create models directory if it doesn't exist
        os.makedirs(model_path, exist_ok=True)
    
    def _download_model(self, model_path, model_url):
        """
        Download the Real-ESRGAN model if it doesn't exist.
        
        Args:
            model_path (str): Path where model should be saved
            model_url (str): URL to download the model from
        
        Returns:
            bool: True if download successful or file exists, False otherwise
        """
        model_file = Path(model_path)
        expected_size = 67040989  # Real-ESRGAN x4plus model size in bytes (~64 MB)
        
        # Check if model already exists and is complete
        if model_file.exists():
            file_size = model_file.stat().st_size
            # Allow 1% size variation for different servers
            if file_size >= expected_size * 0.99:
                print(f"✓ Model already exists: {model_path}")
                print(f"✓ File size: {file_size / 1024 / 1024:.1f} MB")
                return True
            else:
                print(f"⚠ Incomplete model file detected ({file_size / 1024 / 1024:.1f} MB)")
                print(f"   Deleting and re-downloading...")
                try:
                    model_file.unlink()  # Delete incomplete file
                except Exception as e:
                    print(f"✗ Could not delete incomplete file: {e}")
                    return False
        
        print(f"📥 Downloading Real-ESRGAN model (~64 MB)...")
        print(f"From: {model_url}")
        print(f"To: {model_path}")
        print("Please wait for download to complete...")
        print("")
        
        temp_path = str(model_file) + ".tmp"
        
        try:
            # Download with progress indicator to temporary file
            def reporthook(count, block_size, total_size):
                if total_size > 0:
                    percent = int(count * block_size * 100 / total_size)
                    mb_downloaded = count * block_size / 1024 / 1024
                    mb_total = total_size / 1024 / 1024
                    print(f"\rProgress: {percent}% ({mb_downloaded:.1f}/{mb_total:.1f} MB)", end='', flush=True)
            
            # Download to temporary file first
            urllib.request.urlretrieve(model_url, temp_path, reporthook)
            print("")  # New line after progress
            
            # Verify download size
            temp_file = Path(temp_path)
            downloaded_size = temp_file.stat().st_size
            
            if downloaded_size < expected_size * 0.95:
                print(f"\n✗ Download incomplete: {downloaded_size / 1024 / 1024:.1f} MB")
                temp_file.unlink()
                return False
            
            # Move temp file to final location
            temp_file.rename(model_file)
            
            print(f"✓ Model downloaded successfully!")
            print(f"✓ File size: {downloaded_size / 1024 / 1024:.1f} MB")
            return True
            
        except Exception as e:
            print(f"\n✗ Download failed: {e}")
            # Clean up temp file
            if Path(temp_path).exists():
                try:
                    Path(temp_path).unlink()
                except:
                    pass
            print("\nPlease download manually from:")
            print(f"  {model_url}")
            print(f"Save to: {Path(model_path).absolute()}")
            return False
        
    def load_model(self, scale=4):
        """
        Load the Real-ESRGAN pretrained model.
        
        Args:
            scale (int): Upscaling factor (2 or 4). Default is 4x.
        
        Returns:
            bool: True if model loaded successfully
        """
        try:
            # Model weight selection based on scale
            # RealESRGAN_x4plus: General purpose 4x upscaling
            model_name = 'RealESRGAN_x4plus'
            model_url = 'https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth'
            model_file_path = os.path.join(self.model_path, f'{model_name}.pth')
            
            # Download model if it doesn't exist
            if not self._download_model(model_file_path, model_url):
                print("✗ Failed to download model")
                return False
            
            print(f"🎮 Loading model on device: {self.device}")
            
            # Define model architecture (RRDBNet - Residual in Residual Dense Block Network)
            # num_in_ch: Number of input channels (RGB = 3)
            # num_out_ch: Number of output channels (RGB = 3)
            # num_feat: Number of feature channels
            # num_block: Number of RRDB blocks
            # num_grow_ch: Growth channel in dense blocks
            model = RRDBNet(
                num_in_ch=3,
                num_out_ch=3,
                num_feat=64,
                num_block=23,
                num_grow_ch=32,
                scale=scale
            )
            
            # Initialize the Real-ESRGAN upsampler
            # tile: Process image in tiles to save memory (512px tiles prevent RAM overflow)
            # tile_pad: Padding for tiles to avoid seam artifacts
            # pre_pad: Padding before processing to handle edge cases
            # half: Use FP16 precision (True for GPU to save memory, False for CPU)
            self.upsampler = RealESRGANer(
                scale=scale,
                model_path=model_file_path,
                model=model,
                tile=512,  # Process in 512px tiles to save massive amounts of RAM
                tile_pad=10,
                pre_pad=0,
                half=True if self.device == 'cuda' else False,  # FP16 on GPU saves 50% memory
                device=self.device
            )
            
            print(f"✓ Real-ESRGAN model loaded successfully ({model_name})")
            print(f"✓ Device: {self.device}")
            print(f"✓ Scale: {scale}x upscaling")
            return True
            
        except Exception as e:
            print(f"✗ Error loading Real-ESRGAN model: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def enhance_image(self, image_pil):
        """
        Enhance image quality using Real-ESRGAN AI model.
        
        Args:
            image_pil (PIL.Image): Input image as PIL Image object
        
        Returns:
            PIL.Image: Enhanced image or None if error occurs
        """
        try:
            # Convert PIL Image to OpenCV format (BGR)
            # PIL uses RGB, OpenCV uses BGR, so we need to convert
            image_np = np.array(image_pil)
            
            # Handle RGBA images by converting to RGB
            if len(image_np.shape) == 3 and image_np.shape[2] == 4:  # RGBA
                image_np = cv2.cvtColor(image_np, cv2.COLOR_RGBA2RGB)
            
            # Convert RGB to BGR for OpenCV
            image_cv = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)
            
            # Check if model is loaded
            if self.upsampler is None:
                print("Model not loaded. Loading now...")
                if not self.load_model():
                    print("✗ Failed to load model")
                    return None
            
            # AI Enhancement - This is where the magic happens!
            # The model performs super-resolution to enhance image quality
            print("🤖 AI is enhancing your image...")
            print(f"   Input size: {image_pil.size}")
            print(f"   Device: {self.device}")
            
            # outscale=1 uses the model's native scale (4x) - don't double scale!
            enhanced_img, _ = self.upsampler.enhance(image_cv, outscale=1)
            
            # Convert back to RGB for PIL
            enhanced_img_rgb = cv2.cvtColor(enhanced_img, cv2.COLOR_BGR2RGB)
            
            # Convert numpy array back to PIL Image
            enhanced_pil = Image.fromarray(enhanced_img_rgb)
            
            print(f"✓ Image enhancement completed successfully!")
            print(f"   Output size: {enhanced_pil.size}")
            return enhanced_pil
            
        except Exception as e:
            print(f"✗ Error during image enhancement: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def unload_model(self):
        """
        Unload the model from memory to free up resources.
        """
        self.upsampler = None
        print("Model unloaded from memory")


# Factory function for easy model creation
def create_super_resolution_model(device='cpu'):
    """
    Create and return a SuperResolutionModel instance.
    
    Args:
        device (str): 'cpu' or 'cuda'
    
    Returns:
        SuperResolutionModel: Initialized model instance
    """
    model = SuperResolutionModel(device=device)
    return model

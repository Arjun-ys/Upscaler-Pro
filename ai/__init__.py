"""
AI Module Package
=================
This package contains AI-powered image enhancement utilities.
"""

from .super_resolution import SuperResolutionModel, create_super_resolution_model
from .resize_utils import (
    RESOLUTION_PRESETS,
    get_preset_resolution,
    resize_image_with_aspect_ratio,
    resize_to_preset,
    calculate_output_dimensions,
    validate_dimensions,
    get_image_info,
    get_available_presets
)

__all__ = [
    'SuperResolutionModel',
    'create_super_resolution_model',
    'RESOLUTION_PRESETS',
    'get_preset_resolution',
    'resize_image_with_aspect_ratio',
    'resize_to_preset',
    'calculate_output_dimensions',
    'validate_dimensions',
    'get_image_info',
    'get_available_presets'
]

"""
Asset management for PDF Generator.
Handles functional image loading and placeholder generation.
"""
import os
import json
from reportlab.platypus import Image, Spacer
from reportlab.lib.units import cm

_REGISTRY_CACHE = None

def get_asset_path(alias_or_path):
    global _REGISTRY_CACHE
    if _REGISTRY_CACHE is None:
        registry_path = os.path.join('assets', 'registry.json')
        if os.path.exists(registry_path):
            with open(registry_path, 'r', encoding='utf-8') as f:
                _REGISTRY_CACHE = json.load(f)
        else:
            _REGISTRY_CACHE = {}
            
    return _REGISTRY_CACHE.get(alias_or_path, alias_or_path)

def load_image(image_path_or_alias, width_cm=None, height_cm=None, align='CENTER'):
    """
    Safely loads an image. Returns an empty spacer or placeholder if not found.
    """
    actual_path = get_asset_path(image_path_or_alias)
    
    if os.path.exists(actual_path):
        try:
            img = Image(actual_path)
            # Default scaling logic if none provided
            if width_cm and height_cm:
                img.drawWidth = width_cm * cm
                img.drawHeight = height_cm * cm
            elif width_cm:
                aspect = img.imageHeight / float(img.imageWidth)
                img.drawWidth = width_cm * cm
                img.drawHeight = (width_cm * cm) * aspect
            img.hAlign = align
            return img
        except Exception:
            return Spacer(1, 1*cm)
    return Spacer(1, 1*cm)

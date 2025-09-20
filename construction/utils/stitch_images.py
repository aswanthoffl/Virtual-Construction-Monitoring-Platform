import cv2
import numpy as np
import os
from django.conf import settings

def stitch_images(image_paths):
    """
    Stitch multiple images into a panorama
    """
    images = []
    for path in image_paths:
        img = cv2.imread(path)
        if img is not None:
            images.append(img)
    
    if len(images) < 2:
        return None
    
    # Initialize OpenCV stitcher
    stitcher = cv2.Stitcher.create()
    status, stitched = stitcher.stitch(images)
    
    if status == cv2.Stitcher_OK:
        # Save the stitched image
        output_path = os.path.join(settings.MEDIA_ROOT, 'stitched', 'panorama.jpg')
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, stitched)
        return output_path
    else:
        return None
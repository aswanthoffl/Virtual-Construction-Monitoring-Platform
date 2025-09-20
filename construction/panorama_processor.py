import os
import cv2
import numpy as np
from celery import Celery
from django.conf import settings
from .models import Panorama
import logging

logger = logging.getLogger(__name__)

# Configure Celery
app = Celery('panorama_processor')
app.config_from_object('django.conf:settings', namespace='CELERY')

@app.task
def process_panorama(panorama_id):
    panorama = Panorama.objects.get(id=panorama_id)
    
    try:
        panorama.status = 'processing'
        panorama.save()
        
        # Load images
        images = []
        for image_path in panorama.raw_images:
            full_path = os.path.join(settings.MEDIA_ROOT, image_path)
            img = cv2.imread(full_path)
            if img is not None:
                images.append(img)
        
        if len(images) < 2:
            raise ValueError("Need at least 2 images for stitching")
        
        # Stitch images
        stitcher = cv2.Stitcher.create()
        status, result = stitcher.stitch(images)
        
        if status == cv2.Stitcher_OK:
            # Save stitched panorama
            output_path = os.path.join(settings.MEDIA_ROOT, f'panoramas/processed_{panorama_id}.jpg')
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            cv2.imwrite(output_path, result)
            
            # Update panorama
            panorama.image = f'panoramas/processed_{panorama_id}.jpg'
            panorama.status = 'completed'
            panorama.processing_log = 'Successfully stitched panorama'
            
        else:
            raise Exception(f"Stitching failed with status: {status}")
            
    except Exception as e:
        panorama.status = 'failed'
        panorama.processing_log = str(e)
        logger.error(f"Panorama processing failed: {e}")
    
    finally:
        panorama.save()
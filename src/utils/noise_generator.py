# src/utils/noise_generator.py
from PIL import Image, ImageDraw
import numpy as np

def generate_noise_overlay(size, seed):
    width, height = size
    np.random.seed(seed)
    noise = Image.new('L', size, color=255)
    draw = ImageDraw.Draw(noise)
    for i in range(0, width, 2):
        for j in range(0, height, 2):
            if np.random.random() < 0.1:
                draw.point((i, j), fill=128)
    return noise

# NvidiaCore

Test project using NVIDIA's NCore library to apply a Pinhole camera model
to a real image and extract 3D direction vectors from pixel coordinates.

## What this does

Takes an input image, initializes a virtual OpenCV Pinhole camera model
using NCore, and converts the center pixel into a 3D ray vector.
That vector tells you the direction the camera is "looking at"
in 3D space relative to that pixel.

## Project structure

NvidiaCore/
├── test_ncore.py       # Main script
├── requirements.txt    # Dependencies
├── paulista.png        # Input image
├── README.md           # This file
└── .gitignore          # Git ignore rules

## Requirements

- Python 3.8+
- CUDA-compatible environment (CPU mode also supported)

## Setup

pip install -r requirements.txt

## Usage

python test_ncore.py

## Output

The script prints a 3D unit vector representing the direction
of the center pixel in camera space.

Example: [0. 0. 1.] means the camera is pointing straight forward.

## References

- NVIDIA NCore: https://github.com/NVIDIA/ncore
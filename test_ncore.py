import torch
import numpy as np
from PIL import Image
from ncore.impl.data import types
from ncore.impl.sensors.camera import OpenCVPinholeCameraModel

img = Image.open("paulista.png")
w, h = img.size

params = types.OpenCVPinholeCameraModelParameters(
    resolution=np.array([w, h], dtype=np.uint64),
    shutter_type=types.ShutterType.GLOBAL,
    principal_point=np.array([w/2, h/2], dtype=np.float32),
    focal_length=np.array([w*0.8, w*0.8], dtype=np.float32),
    radial_coeffs=np.zeros(6, dtype=np.float32),
    tangential_coeffs=np.zeros(2, dtype=np.float32),
    thin_prism_coeffs=np.zeros(4, dtype=np.float32)
)

model = OpenCVPinholeCameraModel(params, device="cpu")
coords = torch.tensor([[w/2, h/2]], dtype=torch.float32)
rays = model.image_points_to_camera_rays(coords)

print(f"Vetor 3D do centro: {rays[0].numpy()}")
import os
from pathlib import Path

STUDIO = Path(os.environ.get("STUDIO_3D", Path.home() / "studio-3d"))
TEXTURES = STUDIO / "textures"
HDRI     = STUDIO / "hdri"
BLEND    = STUDIO / "blend"
EXR_OUT  = STUDIO / "renders" / "exr"

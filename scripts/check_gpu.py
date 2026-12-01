import bpy
prefs = bpy.context.preferences.addons["cycles"].preferences
print("Blender:", bpy.app.version_string)
for t in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
    try:
        prefs.compute_device_type = t
    except TypeError:
        print(f"{t}: not available")
        continue
    prefs.refresh_devices()
    gpus = [(d.name, d.type) for d in prefs.devices if d.type != "CPU"]
    print(f"{t}:", gpus or "no GPU found")
print("CPU fallback:", [d.name for d in prefs.devices if d.type == "CPU"])

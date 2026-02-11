# 🎮 Enable GPU Acceleration for RTX 4050

Your RTX 4050 will make AI enhancement **10-20x faster**! Follow these steps:

---

## Step 1: Check if NVIDIA Drivers are Installed

Open PowerShell and run:
```powershell
nvidia-smi
```

**Expected Result:**
- Should show your GPU info (RTX 4050)
- If you get "command not found", install drivers from: https://www.nvidia.com/download/index.aspx

---

## Step 2: Uninstall CPU-Only PyTorch

```powershell
pip uninstall torch torchvision torchaudio -y
```

---

## Step 3: Install PyTorch with CUDA Support

### For CUDA 11.8 (Recommended - Most Compatible):
```powershell
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### For CUDA 12.1 (Latest):
```powershell
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

*Note: This download is ~2-3 GB but includes everything needed for GPU acceleration.*

---

## Step 4: Verify GPU is Working

Run this Python test:
```powershell
python -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}'); print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else None}')"
```

**Expected Output:**
```
CUDA Available: True
GPU: NVIDIA GeForce RTX 4050
```

---

## Step 5: Run the App

```powershell
python app.py
```

**You should see at startup:**
```
🎮 GPU detected! Using: NVIDIA GeForce RTX 4050
```

---

## Performance Comparison

### CPU (Current):
- Small image (1920×1080): ~30-60 seconds
- Large image (4K): 2-5 minutes

### RTX 4050 GPU (After Setup):
- Small image (1920×1080): **~3-5 seconds** ⚡
- Large image (4K): **~15-30 seconds** ⚡

**That's 10-20x faster!**

---

## Troubleshooting

### Issue: "CUDA out of memory"
**Solution:** The app already uses tiling (512px chunks) - this shouldn't happen.

### Issue: GPU not detected after install
**Solution:** 
1. Restart your terminal
2. Run the verification command again
3. Make sure NVIDIA drivers are up to date

### Issue: "RuntimeError: Found no NVIDIA driver"
**Solution:** Install/update NVIDIA drivers from https://www.nvidia.com/download/index.aspx

---

## Quick Commands Cheat Sheet

```powershell
# Check NVIDIA driver
nvidia-smi

# Uninstall CPU PyTorch
pip uninstall torch torchvision torchaudio -y

# Install GPU PyTorch (CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify GPU works
python -c "import torch; print(torch.cuda.is_available())"

# Run app
python app.py
```

---

**Your app already has GPU auto-detection built in - once PyTorch+CUDA is installed, it will automatically use your RTX 4050!** 🚀

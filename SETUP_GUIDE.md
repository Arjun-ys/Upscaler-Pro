# 🚀 QUICK SETUP GUIDE - AI Image Upscaler

## Prerequisites
- Windows 10/11
- Python 3.11 installed
- VS Code (optional but recommended)

---

## ⚡ SETUP STEPS (5 Minutes)

### 1️⃣ Open Terminal in Project Folder

**Option A: Using File Explorer**
1. Navigate to: `C:\Users\maina\Documents\Absolute_projects\AI_upscaler`
2. Type `powershell` in the address bar
3. Press Enter

**Option B: Using VS Code**
1. Open VS Code
2. File → Open Folder → Select `AI_upscaler` folder
3. Terminal → New Terminal

---

### 2️⃣ Create Virtual Environment

Copy and paste this command:

```powershell
python -m venv venv
```

**What it does:** Creates an isolated Python environment

---

### 3️⃣ Activate Virtual Environment

**For PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**For Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

**Expected result:** You should see `(venv)` before your prompt

**If you get an error about execution policy:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then retry step 3.

---

### 4️⃣ Upgrade pip

```powershell
python -m pip install --upgrade pip
```

**What it does:** Ensures latest package installer

---

### 5️⃣ Install All Dependencies

```powershell
pip install -r requirements.txt
```

**Duration:** 5-10 minutes (downloads ~2GB of libraries)

**Progress:** You'll see downloads and installations scrolling

**Common packages being installed:**
- PyTorch (large - ~800MB)
- Real-ESRGAN
- customtkinter
- OpenCV
- Pillow

---

### 6️⃣ Run the Application

```powershell
python app.py
```

**First run:** Will automatically download Real-ESRGAN model (~65MB)

**Expected:** Application window should open with dark theme

---

## ✅ VERIFICATION CHECKLIST

- [ ] Virtual environment activated (see `(venv)` in terminal)
- [ ] No errors during `pip install`
- [ ] Application window opens successfully
- [ ] Can click "Select Image" button

---

## 🎮 QUICK TEST

1. Click **"Select Image (JPG/PNG)"**
2. Choose any JPG or PNG image
3. Leave preset at **"5K"**
4. Click **"✨ Enhance Image"**
5. Wait 20-60 seconds
6. Enhanced image appears in preview
7. Click **"💾 Download"** to save

---

## 🔧 TROUBLESHOOTING

### Problem: "python is not recognized"
**Solution:** Install Python 3.11 from python.org

### Problem: "Execution Policy Error"
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: "pip install fails"
**Solution:**
```powershell
python -m pip install --upgrade pip
python -m pip install --upgrade setuptools wheel
pip install -r requirements.txt
```

### Problem: "Application crashes on enhance"
**Solution:**
- Try smaller image (under 1920×1080)
- Check if virtual environment is activated
- Restart application

### Problem: "Slow processing"
**Explanation:** Normal for CPU processing (15-60 seconds per image)

---

## 📖 FILE PURPOSES

| File | Purpose |
|------|---------|
| `app.py` | Main application (GUI) |
| `ai/super_resolution.py` | AI enhancement logic |
| `ai/resize_utils.py` | Resolution & resizing |
| `requirements.txt` | Dependencies list |
| `models/` | Stores AI model weights |
| `venv/` | Virtual environment |

---

## 🎯 USAGE WORKFLOW

```
1. Upload Image
   ↓
2. Choose Resolution (Preset or Custom)
   ↓
3. Click "Enhance Image"
   ↓
4. Wait for AI Processing
   ↓
5. Preview Enhanced Image
   ↓
6. Download OR Discard
```

---

## 💡 TIPS FOR STUDENTS

1. **Always activate venv before running:**
   ```powershell
   .\venv\Scripts\Activate.ps1
   python app.py
   ```

2. **Close app from terminal:**
   - Press `Ctrl + C` in terminal
   - Or close window normally

3. **Update dependencies:**
   ```powershell
   pip install --upgrade -r requirements.txt
   ```

4. **Check installed packages:**
   ```powershell
   pip list
   ```

5. **Deactivate virtual environment:**
   ```powershell
   deactivate
   ```

---

## 🚀 NEXT STEPS

After successful setup:

1. **Test with different images:**
   - Small images (800×600)
   - Medium images (1920×1080)
   - Different formats (JPG, PNG)

2. **Try all resolution presets:**
   - 5K (5120×2880)
   - 6K (6144×3160)
   - 7K (7168×4032)
   - 8K (7680×4320)

3. **Experiment with custom dimensions:**
   - Enter custom width and height
   - Test aspect ratio preservation

4. **Explore the code:**
   - Open files in VS Code
   - Read comments
   - Understand structure

---

## 📞 GETTING HELP

**Check these in order:**

1. ✅ Is virtual environment activated? (`(venv)` visible?)
2. ✅ Are all dependencies installed? (`pip list`)
3. ✅ Is Python 3.11 being used? (`python --version`)
4. ✅ Any error messages? (read carefully)
5. ✅ Check README.md for detailed troubleshooting

---

**🎉 Ready to enhance some images!**

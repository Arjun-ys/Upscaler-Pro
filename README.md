# 🚀 AI Image Upscaler - Desktop Application

A complete desktop AI application for enhancing image quality using Real-ESRGAN super-resolution with a modern GUI built with customtkinter.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## ✨ Features

- 🎨 **AI-Powered Enhancement**: Uses Real-ESRGAN for state-of-the-art image super-resolution
- 📐 **Flexible Resolution Options**: 
  - Preset resolutions: 5K, 6K, 7K, 8K
  - Custom width and height input
- 🖼️ **Live Preview**: See enhanced image before saving
- 💾 **Download or Discard**: Choose to save or discard enhanced images
- 🖥️ **CPU Compatible**: Works on systems without GPU
- 🎯 **User-Friendly Interface**: Modern dark-themed GUI using customtkinter

## 📋 Requirements

- Windows 10/11
- Python 3.11
- 4GB+ RAM recommended
- 500MB free disk space (for models)

## 🛠️ Installation & Setup

### Step 1: Create Virtual Environment

Open PowerShell or Command Prompt in the project directory:

```powershell
# Create virtual environment
python -m venv venv
```

### Step 2: Activate Virtual Environment

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

You should see `(venv)` prefix in your terminal.

### Step 3: Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

**Note:** This may take 5-10 minutes as it downloads PyTorch and other large libraries.

### Step 5: First Run (Model Download)

The first time you run the application, Real-ESRGAN will automatically download its pretrained model (~65 MB). This only happens once.

```powershell
python app.py
```

## 🎮 How to Use

### 1. Upload Image
- Click **"Select Image (JPG/PNG)"**
- Choose a JPG or PNG file from your computer
- Image info will display showing dimensions

### 2. Choose Resolution

**Option A: Use Preset**
- Select from dropdown: 5K, 6K, 7K, or 8K
- Maintains aspect ratio automatically

**Option B: Custom Dimensions**
- Enter desired width (e.g., 3840)
- Enter desired height (e.g., 2160)
- Maintains aspect ratio automatically

### 3. Enhance Image
- Click **"✨ Enhance Image"**
- Wait for AI processing (15-60 seconds depending on image size)
- Enhanced image appears in preview

### 4. Download or Discard

**Download:**
- Click **"💾 Download"**
- Choose save location
- Select format (PNG or JPEG)

**Discard:**
- Click **"🗑️ Discard"**
- Enhanced image is deleted
- Returns to original image

## 📁 Project Structure

```
AI_upscaler/
│
├── venv/                      # Virtual environment (created by you)
├── models/                    # AI model weights (auto-downloaded)
│
├── ai/                        # AI modules package
│   ├── __init__.py           # Package initialization
│   ├── super_resolution.py   # Real-ESRGAN AI implementation
│   └── resize_utils.py       # Resolution & resizing utilities
│
├── app.py                    # Main GUI application
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## 🔧 Troubleshooting

### Issue: "PowerShell Execution Policy Error"

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then retry activating the virtual environment.

### Issue: "Module Not Found Error"

**Solution:**
Ensure virtual environment is activated and dependencies are installed:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Issue: "Out of Memory Error"

**Solution:**
- Try smaller images (under 2000×2000 pixels)
- Close other applications
- Increase system virtual memory

### Issue: "Slow Processing"

**Explanation:**
- CPU processing is slower than GPU
- Typical processing time: 15-60 seconds per image
- Larger images take longer

## 📦 Dependencies Explained

| Library | Purpose |
|---------|---------|
| `customtkinter` | Modern GUI framework with dark theme support |
| `Pillow` | Image loading, manipulation, and saving |
| `opencv-python` | Advanced image processing operations |
| `torch` | PyTorch deep learning framework (CPU version) |
| `torchvision` | PyTorch computer vision utilities |
| `realesrgan` | Real-ESRGAN AI super-resolution model |
| `basicsr` | Super-resolution framework (required by Real-ESRGAN) |
| `numpy` | Numerical computing and array operations |

## 🎓 For Students

### Learning Opportunities

This project demonstrates:
- **GUI Development**: customtkinter for modern interfaces
- **AI/ML Integration**: Using pretrained models in applications
- **Image Processing**: PIL and OpenCV operations
- **Threading**: Background processing to keep UI responsive
- **Error Handling**: User-friendly error messages
- **Project Structure**: Modular code organization

### Extending the Project

Ideas for enhancements:
- Add batch processing for multiple images
- Implement drag-and-drop upload
- Add before/after slider comparison
- Support more image formats (TIFF, BMP)
- Add image filters (blur, sharpen, etc.)
- Save processing history
- Add zoom functionality in preview

## 📝 License

This project is for educational purposes. 

**Important:**
- Real-ESRGAN is licensed under BSD-3-Clause
- For commercial use, review individual library licenses

## 🙏 Acknowledgments

- **Real-ESRGAN**: [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)
- **customtkinter**: [TomSchimansky/CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)

## 💡 Tips

1. **Image Size**: Start with medium-sized images (800×600 to 1920×1080)
2. **Format**: PNG preserves quality better than JPEG
3. **Aspect Ratio**: Always maintained to prevent distortion
4. **Processing Time**: Be patient - AI enhancement takes time on CPU
5. **Model Storage**: The downloaded model stays in `models/` folder

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure Python 3.11 is being used
4. Check that virtual environment is activated

---

**Built with ❤️ for students learning Python & AI**

# 🔄 APPLICATION WORKFLOW - Visual Guide

## 📊 Complete Application Flow

```
╔═══════════════════════════════════════════════════════════════╗
║                    APPLICATION STARTUP                         ║
╚═══════════════════════════════════════════════════════════════╝
                              │
                              ▼
        ┌─────────────────────────────────────┐
        │  1. Create customtkinter window     │
        │  2. Setup UI components             │
        │  3. Initialize state variables      │
        │  4. Load AI model (background)      │
        └─────────────────┬───────────────────┘
                          │
                          ▼
        ┌─────────────────────────────────────┐
        │      APPLICATION READY STATE         │
        │                                      │
        │  Status: "Ready"                     │
        │  Enhance Button: DISABLED            │
        │  Download Button: DISABLED           │
        │  Discard Button: DISABLED            │
        └─────────────────┬───────────────────┘
                          │
                          │ USER CLICKS "UPLOAD"
                          ▼

╔═══════════════════════════════════════════════════════════════╗
║                       IMAGE UPLOAD FLOW                        ║
╚═══════════════════════════════════════════════════════════════╝

    ┌──────────────────────┐
    │ Click Upload Button  │
    └──────────┬───────────┘
               │
               ▼
    ┌──────────────────────┐
    │ File Dialog Opens    │
    │ (JPG/PNG filter)     │
    └──────────┬───────────┘
               │
               ├─── User Cancels ──→ Return (no change)
               │
               ▼ User Selects File
    ┌──────────────────────┐
    │  Load Image with PIL │
    └──────────┬───────────┘
               │
               ▼
    ┌──────────────────────┐          ┌─────────────────┐
    │  Convert to RGB      │────✗────→│  Show Error     │
    │  (if RGBA/other)     │  Fails   │  Return to Home │
    └──────────┬───────────┘          └─────────────────┘
               │ Success
               ▼
    ┌──────────────────────┐
    │ Store in             │
    │ self.original_image  │
    └──────────┬───────────┘
               │
               ▼
    ┌──────────────────────┐
    │ Display Preview      │
    │ Update Image Info    │
    └──────────┬───────────┘
               │
               ▼
    ┌──────────────────────┐
    │ Enable Enhance Button│
    └──────────┬───────────┘
               │
               ▼
    ╔═══════════════════════════╗
    ║   IMAGE LOADED STATE      ║
    ║                           ║
    ║  Status: "Image loaded ✓" ║
    ║  Enhance: ENABLED         ║
    ║  Download: DISABLED       ║
    ║  Discard: DISABLED        ║
    ╚═══════════════════════════╝

╔═══════════════════════════════════════════════════════════════╗
║                    IMAGE ENHANCEMENT FLOW                      ║
╚═══════════════════════════════════════════════════════════════╝

    ┌──────────────────────────────┐
    │ User Clicks "Enhance Image"  │
    └──────────────┬───────────────┘
                   │
                   ▼
    ┌──────────────────────────────┐
    │ Get Target Resolution        │
    └──────────────┬───────────────┘
                   │
                   ├── Custom Width/Height Entered?
                   │   │
                   │   ├─ YES ──→ Parse & Validate Custom
                   │   │
                   │   └─ NO ───→ Use Selected Preset (5K/6K/7K/8K)
                   │
                   ▼
    ┌──────────────────────────────┐          ┌─────────────────┐
    │ Validate Dimensions          │────✗────→│  Show Error     │
    └──────────────┬───────────────┘          │  Return         │
                   │ Valid                    └─────────────────┘
                   ▼
    ┌──────────────────────────────┐
    │ Set Processing Flag = TRUE   │
    │ Disable All Buttons          │
    └──────────────┬───────────────┘
                   │
                   ▼
    ┌──────────────────────────────┐
    │ Create Background Thread     │
    │ (Non-blocking)               │
    └──────────────┬───────────────┘
                   │
                   ▼
╔══════════════════════════════════════════════════════════════╗
║              BACKGROUND THREAD PROCESSING                     ║
╚══════════════════════════════════════════════════════════════╝

         ┌────────────────────────────┐
         │ STEP 1: AI Enhancement     │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Update: "AI enhancing..."  │
         │ Progress Bar: 30%          │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Check if model loaded      │
         └─────────────┬──────────────┘
                       │
                       ├─ NO → Load Real-ESRGAN model
                       │
                       ▼ YES
         ┌────────────────────────────┐
         │ Call ai_model.enhance()    │
         │                            │
         │ • Convert PIL → NumPy      │
         │ • RGB → BGR                │
         │ • Feed to neural network   │
         │ • AI upscales 4x           │
         │ • BGR → RGB                │
         │ • NumPy → PIL              │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐          ┌──────────────┐
         │ AI Enhancement Result      │────✗────→│ Show Error   │
         └─────────────┬──────────────┘  Failed  │ Cleanup      │
                       │ Success                 └──────────────┘
                       ▼
         ┌────────────────────────────┐
         │ Progress Bar: 60%          │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ STEP 2: Resize to Target   │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Update: "Resizing..."      │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Apply Target Resolution    │
         │                            │
         │ IF Custom:                 │
         │   resize_with_aspect()     │
         │ ELSE:                      │
         │   resize_to_preset()       │
         │                            │
         │ Method: Lanczos (HQ)       │
         │ Maintain Aspect: YES       │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Progress Bar: 90%          │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Store Enhanced Image       │
         │ self.enhanced_image = ...  │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Update: "Preparing..."     │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Display Preview            │
         │ (Downscale for display)    │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Enable Download & Discard  │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Progress Bar: 100%         │
         │ Status: "Complete ✓"       │
         └─────────────┬──────────────┘
                       │
                       ▼
         ┌────────────────────────────┐
         │ Set Processing Flag = FALSE│
         │ Enable Buttons             │
         └─────────────┬──────────────┘
                       │
                       ▼
    ╔═══════════════════════════════════╗
    ║      ENHANCED IMAGE STATE         ║
    ║                                   ║
    ║  Status: "Enhancement complete ✓" ║
    ║  Enhance: ENABLED                 ║
    ║  Download: ENABLED ✨             ║
    ║  Discard: ENABLED ✨              ║
    ╚═══════════════════════════════════╝

╔═══════════════════════════════════════════════════════════════╗
║                     DOWNLOAD IMAGE FLOW                        ║
╚═══════════════════════════════════════════════════════════════╝

    ┌─────────────────────────┐
    │ Click Download Button   │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Open Save File Dialog   │
    │ Default: PNG            │
    └────────────┬────────────┘
                 │
                 ├─── User Cancels ──→ Return (no save)
                 │
                 ▼ User Chooses Location
    ┌─────────────────────────┐
    │ Get File Path & Format  │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ IF .jpg/.jpeg:          │
    │   Save as JPEG (Q=95)   │
    │ ELSE:                   │
    │   Save as PNG           │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐          ┌─────────────────┐
    │ enhanced_image.save()   │────✗────→│  Show Error     │
    └────────────┬────────────┘  Fails   └─────────────────┘
                 │ Success
                 ▼
    ┌─────────────────────────┐
    │ Show Success Message    │
    │ "Image saved!"          │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Status: "Downloaded ✓"  │
    └─────────────────────────┘
                 │
                 │ (Stay in ENHANCED state)
                 │ (User can download again)
                 ▼

╔═══════════════════════════════════════════════════════════════╗
║                     DISCARD IMAGE FLOW                         ║
╚═══════════════════════════════════════════════════════════════╝

    ┌─────────────────────────┐
    │ Click Discard Button    │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Show Confirmation Dialog│
    │ "Are you sure?"         │
    └────────────┬────────────┘
                 │
                 ├─── User Clicks NO ──→ Return (keep image)
                 │
                 ▼ User Clicks YES
    ┌─────────────────────────┐
    │ Delete Enhanced Image   │
    │ self.enhanced_image=None│
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Show Original in Preview│
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Disable Download        │
    │ Disable Discard         │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Reset Progress Bar      │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Status: "Discarded"     │
    └────────────┬────────────┘
                 │
                 ▼
    ╔═══════════════════════════╗
    ║   BACK TO LOADED STATE    ║
    ║                           ║
    ║  Original image showing   ║
    ║  Can enhance again        ║
    ╚═══════════════════════════╝

╔═══════════════════════════════════════════════════════════════╗
║                    STATE TRANSITION TABLE                      ║
╚═══════════════════════════════════════════════════════════════╝

┌────────────┬──────────┬──────────┬──────────┬──────────┐
│   STATE    │  Upload  │ Enhance  │ Download │ Discard  │
├────────────┼──────────┼──────────┼──────────┼──────────┤
│ INITIAL    │ ENABLED  │ DISABLED │ DISABLED │ DISABLED │
├────────────┼──────────┼──────────┼──────────┼──────────┤
│ LOADED     │ ENABLED  │ ENABLED  │ DISABLED │ DISABLED │
├────────────┼──────────┼──────────┼──────────┼──────────┤
│ PROCESSING │ DISABLED │ DISABLED │ DISABLED │ DISABLED │
├────────────┼──────────┼──────────┼──────────┼──────────┤
│ ENHANCED   │ ENABLED  │ ENABLED  │ ENABLED  │ ENABLED  │
└────────────┴──────────┴──────────┴──────────┴──────────┘

╔═══════════════════════════════════════════════════════════════╗
║                      ERROR HANDLING FLOW                       ║
╚═══════════════════════════════════════════════════════════════╝

    Any Error Occurs
         │
         ▼
    ┌─────────────────────────┐
    │ Catch Exception         │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Show Error Dialog       │
    │ (User-friendly message) │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Update Status: "Error ✗"│
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Reset Progress Bar      │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Re-enable Buttons       │
    └────────────┬────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ Set Processing=FALSE    │
    └────────────┬────────────┘
                 │
                 ▼
    Return to Previous State

╔═══════════════════════════════════════════════════════════════╗
║                    KEY TECHNICAL CONCEPTS                      ║
╚═══════════════════════════════════════════════════════════════╝

1. THREADING
   ├─ Main Thread: GUI (always responsive)
   └─ Worker Thread: AI processing (blocks here, not GUI)

2. IMAGE FORMATS
   ├─ PIL Image (Python object)
   ├─ NumPy Array (AI processing)
   ├─ PhotoImage (GUI display)
   └─ File (disk storage)

3. RESOLUTION HANDLING
   ├─ Original → AI Enhance (4x) → Resize to Target
   └─ Example: 500×500 → 2000×2000 → 5120×2880

4. MEMORY MANAGEMENT
   ├─ original_image (kept)
   ├─ enhanced_image (created/deleted)
   └─ preview_image (temporary)

5. STATE MANAGEMENT
   ├─ Flags: is_processing
   ├─ Images: original/enhanced/preview
   └─ UI: Button enable/disable

╔═══════════════════════════════════════════════════════════════╗
║                      TIMING ESTIMATES                          ║
╚═══════════════════════════════════════════════════════════════╝

Application Startup:    2-5 seconds
AI Model Loading:       5-10 seconds (background)
Image Upload:           0.5-1 second
AI Enhancement:         15-60 seconds (depends on size)
Resize:                 1-2 seconds
Preview Update:         0.5-1 second
Save to Disk:           2-5 seconds

TOTAL END-TO-END:       ~25-80 seconds per image

```

---

**💡 Tip:** Follow this diagram while using the app to understand each step!

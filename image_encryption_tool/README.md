# Image Encryption Tool - Pixel Manipulation

## 🎯 Project Overview

This is an **Image Encryption Tool** created for a cybersecurity internship task. The program uses various pixel manipulation techniques to encrypt and decrypt images, making them unreadable without the correct encryption key.

## 📋 Task Requirements

**TASK 02:** Develop a simple image encryption tool using pixel manipulation. Support operations like swapping pixel values or applying a basic mathematical operation to each pixel.

## ✨ Features

### Core Encryption Methods:

1. **🔐 XOR Encryption**
   - Binary XOR operation on each pixel
   - Fast and reversible
   - Symmetric encryption (same key for encrypt/decrypt)

2. **🔀 Pixel Swap**
   - Randomly shuffles pixel positions
   - Based on encryption key as seed
   - Completely scrambles the image

3. **➕ Mathematical Operation**
   - Adds value to each pixel
   - Modulo operation for overflow
   - Simple but effective

4. **🌈 RGB Channel Shift**
   - Rotates color channels (R→G→B→R)
   - Changes image colors dramatically
   - Works on color images

### Additional Features:

- ✅ **User-Friendly GUI** - Modern, intuitive interface
- ✅ **Multiple Image Formats** - Supports PNG, JPG, JPEG, BMP, GIF
- ✅ **Real-Time Preview** - See original and processed images side-by-side
- ✅ **Save Functionality** - Export encrypted/decrypted images
- ✅ **Encryption Key** - Customizable numeric key for security
- ✅ **Error Handling** - Comprehensive validation and error messages

## 🖥️ System Requirements

- **Operating System**: Windows 7/8/10/11 (also compatible with macOS and Linux)
- **Python**: Version 3.6 or higher
- **Dependencies**: 
  - Pillow (PIL) - Image processing
  - NumPy - Pixel array manipulation
  - tkinter - GUI (included with Python)

## 📦 Installation

### Step 1: Check Python Installation

Open Command Prompt and verify Python is installed:

```bash
python --version
```

If not installed, download from: https://www.python.org/downloads/

**Important**: Check "Add Python to PATH" during installation

### Step 2: Extract the Project

Extract the `image_encryption_tool.zip` file to your desired location.

### Step 3: Install Dependencies

Open Command Prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- Pillow (for image processing)
- NumPy (for pixel manipulation)

## 🚀 Running the Program

### Method 1: Using Windows Batch File (Easiest)

Double-click on `run_windows.bat` file in the project folder.

The script will:
1. Check for Python installation
2. Install required dependencies
3. Launch the program automatically

### Method 2: Using Python Command

```bash
python image_encryptor.py
```

### Method 3: Direct Python File

Double-click on `image_encryptor.py` (if Python is associated with .py files)

## 📖 How to Use

### Encrypting an Image

1. **Select Image**
   - Click "📁 Select Image" button
   - Choose an image file (PNG, JPG, etc.)
   - Image will appear in the "Original Image" panel

2. **Choose Encryption Method**
   - Select one of the four methods:
     - XOR Encryption (recommended)
     - Pixel Swap (most scrambled)
     - Math Operation (simple)
     - RGB Shift (color change)

3. **Set Encryption Key**
   - Enter a numeric key (e.g., 12345)
   - Remember this key for decryption!
   - Larger numbers = stronger encryption

4. **Encrypt**
   - Click "🔒 Encrypt Image" button
   - Encrypted image appears in right panel

5. **Save Result**
   - Click "💾 Save Result" button
   - Choose location and filename
   - Image is saved!

### Decrypting an Image

1. **Load Encrypted Image**
   - Click "📁 Select Image"
   - Choose the encrypted image file

2. **Use Same Settings**
   - Select the SAME encryption method
   - Enter the SAME encryption key

3. **Decrypt**
   - Click "🔓 Decrypt Image" button
   - Original image appears in right panel

4. **Save Result**
   - Click "💾 Save Result" to save decrypted image

## 🎓 Encryption Methods Explained

### 1. XOR Encryption

**How it works:**
- Each pixel value is XORed with the encryption key
- XOR operation: `encrypted_pixel = original_pixel XOR key`
- Same operation decrypts: `original_pixel = encrypted_pixel XOR key`

**Example:**
```
Original Pixel: 150
Key: 75
Encrypted: 150 XOR 75 = 221
Decrypted: 221 XOR 75 = 150 ✓
```

**Best For:** General purpose encryption, fast processing

### 2. Pixel Swap

**How it works:**
- Pixels are randomly shuffled based on encryption key
- Key is used as random seed for reproducibility
- Image becomes completely scrambled

**Example:**
```
Original positions: [0, 1, 2, 3, 4, 5, ...]
Shuffled (key=123): [3, 0, 5, 1, 4, 2, ...]
```

**Best For:** Maximum visual scrambling, pattern hiding

### 3. Mathematical Operation

**How it works:**
- Adds encryption value to each pixel
- Uses modulo 256 to prevent overflow
- `encrypted = (original + key) % 256`
- `decrypted = (encrypted - key) % 256`

**Example:**
```
Original Pixel: 100
Key: 12345 → Operation Value: 71
Encrypted: (100 + 71) % 256 = 171
Decrypted: (171 - 71) % 256 = 100 ✓
```

**Best For:** Simple encryption, educational purposes

### 4. RGB Channel Shift

**How it works:**
- Rotates RGB color channels
- Red → Green, Green → Blue, Blue → Red
- Shift amount based on key % 3

**Example:**
```
Original: RGB(255, 100, 50)
Shift 1: RGB(50, 255, 100)  # R→G, G→B, B→R
Shift 2: RGB(100, 50, 255)  # R→B, G→R, B→G
```

**Best For:** Color images, visual scrambling

## 🛠️ Technical Details

### Project Structure

```
image_encryption_tool/
│
├── image_encryptor.py    # Main program (520+ lines)
├── README.md             # This documentation
├── requirements.txt      # Python dependencies
├── run_windows.bat       # Windows launcher
└── sample_images/        # (You can add test images here)
```

### Code Features

- **Object-Oriented Design**: Clean class-based architecture
- **NumPy Arrays**: Efficient pixel manipulation
- **PIL/Pillow**: Professional image processing
- **Error Handling**: Comprehensive validation
- **GUI Framework**: tkinter for cross-platform support

### Supported Image Formats

- ✅ PNG (.png) - Recommended for lossless quality
- ✅ JPEG (.jpg, .jpeg) - Common format
- ✅ BMP (.bmp) - Bitmap images
- ✅ GIF (.gif) - Animated gifs (first frame)

## 🐛 Troubleshooting

### "Python is not recognized"

**Solution**: Python not in PATH. Reinstall Python with "Add to PATH" checked.

### "No module named 'PIL'"

**Solution**: Install Pillow:
```bash
pip install Pillow
```

### "No module named 'numpy'"

**Solution**: Install NumPy:
```bash
pip install numpy
```

### "Image appears distorted after encryption"

**This is normal!** Encryption is designed to scramble the image. Use decryption with the same key to restore it.

### "Decrypted image doesn't match original"

**Check:**
1. Using the SAME encryption method?
2. Using the SAME encryption key?
3. Did you encrypt the correct image?

### "Program window doesn't appear"

**Solution:**
1. Run from Command Prompt to see errors
2. Check if Python and dependencies are installed
3. Try updating Pillow and NumPy:
   ```bash
   pip install --upgrade Pillow numpy
   ```

## 📊 Example Use Cases

### Use Case 1: Protecting Personal Photos

```
1. Encrypt personal photos before storing in cloud
2. Use strong encryption key (e.g., 987654321)
3. Keep key safe and separate from images
4. Decrypt when needed with the key
```

### Use Case 2: Learning Cryptography

```
1. Test different encryption methods
2. Compare visual results
3. Understand how pixel manipulation works
4. Experiment with different keys
```

### Use Case 3: Image Steganography Preparation

```
1. Encrypt sensitive image first
2. Use encrypted image for steganography
3. Double layer of security
```

## 🎯 Assignment Submission Checklist

- ✅ Program encrypts images using pixel manipulation
- ✅ Multiple encryption methods implemented:
  - ✅ XOR encryption
  - ✅ Pixel swapping
  - ✅ Mathematical operations
  - ✅ RGB channel manipulation
- ✅ Decryption functionality working
- ✅ User-friendly GUI implemented
- ✅ Save/Load functionality
- ✅ Error handling and validation
- ✅ Windows compatible
- ✅ Comprehensive documentation
- ✅ All files packaged in ZIP

## 🔒 Security Notes

⚠️ **Educational Tool Warning:**

This tool is designed for **educational purposes** and basic image protection. It is NOT suitable for:

- Military-grade encryption
- Professional security applications
- Protecting highly sensitive data

For real-world security needs, use:
- AES (Advanced Encryption Standard)
- RSA (for public-key cryptography)
- Professional encryption libraries (cryptography, PyCrypto)

## 📚 Learning Outcomes

By completing this project, you have:

1. ✅ Implemented multiple encryption algorithms
2. ✅ Worked with pixel-level image manipulation
3. ✅ Built a complete GUI application
4. ✅ Used NumPy for array operations
5. ✅ Understood encryption/decryption concepts
6. ✅ Applied error handling best practices
7. ✅ Created user-friendly software

## 🌟 Future Enhancements (Optional)

- Add password-based encryption (hash to key)
- Implement AES encryption for real security
- Batch processing multiple images
- Encryption strength meter
- Image comparison tool
- Watermarking features

## 📞 Support

If you encounter issues:

1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure you're using Python 3.6+
4. Read error messages carefully

## 📄 License

This project is created for educational purposes as part of a cybersecurity internship assignment.

---

## 🎓 Credits

**Cybersecurity Internship - Task 02**  
**Image Encryption Tool using Pixel Manipulation**

Developed with Python, Pillow, NumPy, and tkinter.

---

**Happy Encrypting! 🔐**

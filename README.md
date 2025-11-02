# QR_Decoders

A comprehensive collection of barcode and QR code decoders supporting multiple formats including QR codes, Data Matrix, Aztec, MaxiCode, PDF417, and standard barcodes.

## Author
**nzizaprince**

## Supported Barcode Formats

- **QR Code** - Quick Response codes
- **Data Matrix** - 2D matrix barcodes
- **Aztec Code** - Compact 2D barcodes
- **MaxiCode** - Postal service barcodes
- **PDF417** - Portable Data File barcodes
- **Standard Barcodes** - EAN, UPC, Code128, etc.

## Files Overview

### 1. `QR_code.py`
Decodes QR codes using dual methods (OpenCV and pyzbar) for maximum compatibility.

**Features:**
- Primary decoder: OpenCV QRCodeDetector
- Fallback decoder: pyzbar
- Visual annotation of detected codes
- Automatic image saving with annotations

**Usage:**
```python
python QR_code.py
```

**Dependencies:**
- opencv-python (cv2)
- numpy
- pyzbar

### 2. `Data_matrix.py`
Decodes Data Matrix barcodes commonly used in industrial applications.

**Features:**
- Decodes multiple Data Matrix codes in a single image
- Draws bounding rectangles around detected codes
- Annotates decoded data on the image

**Usage:**
```python
python Data_matrix.py
```

**Dependencies:**
- opencv-python (cv2)
- pylibdmtx
- numpy

### 3. `aztec_decode.py`
Specialized decoder for Aztec barcodes with configurable layers and channels.

**Features:**
- Configurable layer support
- Multi-channel processing (RGB/Alpha)
- GIF format support
- Automatic dimension calculation

**Usage:**
```python
python aztec_decode.py
```

**Configuration:**
- `image_path`: Path to the Aztec code image
- `layers`: Number of layers (affects code dimensions)
- `channel`: Color channel to use (default: 2)

**Dependencies:**
- imageio
- numpy
- Pillow (PIL)
- pyztec

### 4. `maxicode_decode.py`
Decodes MaxiCode barcodes using ZXing library via Docker.

**Features:**
- Docker-based ZXing decoder
- Barcode position detection
- Visual polygon annotation
- Bounding box visualization

**Usage:**
```python
python maxicode_decode.py
```

**Requirements:**
- Docker installed and running
- ZXing JAR files:
  - `javase-3.5.0.jar`
  - `core-3.5.0.jar`
  - `jcommander-1.82.jar`
- Image file: `id-nzizaprince.png`

**Dependencies:**
- opencv-python (cv2)
- numpy
- Docker

### 5. `PDF417_code_reader.py`
Decodes PDF417 barcodes using ZXing library via Docker.

**Features:**
- Docker-based ZXing decoder
- Position detection and visualization
- Polygon boundary drawing
- Annotated output images

**Usage:**
```python
python PDF417_code_reader.py
```

**Requirements:**
- Docker installed and running
- ZXing JAR files:
  - `javase-3.5.0.jar`
  - `core-3.5.0.jar`
  - `jcommander-1.82.jar`
- Image file: `id-nzizaprince.png`

**Dependencies:**
- opencv-python (cv2)
- numpy
- Docker

### 6. `barcode_reader.py`
General-purpose barcode decoder supporting multiple 1D and 2D formats.

**Features:**
- Multi-format barcode support
- Polygon boundary detection
- Text annotation on decoded data
- Automatic image saving

**Usage:**
```python
python barcode_reader.py
```

**Supported Formats:**
- EAN-13, EAN-8
- UPC-A, UPC-E
- Code 128, Code 39
- And many more via pyzbar

**Dependencies:**
- opencv-python (cv2)
- numpy
- pyzbar

### 7. `qr_code_reader.py`
Simple QR code reader using OpenCV's built-in detector.

**Features:**
- Fast QR code detection
- Bounding box visualization
- Minimal dependencies

**Usage:**
```python
python qr_code_reader.py
```

**Dependencies:**
- opencv-python (cv2)

## Installation

### Python Dependencies

Install all required Python packages:

```bash
pip install opencv-python numpy pyzbar pylibdmtx imageio pillow pyztec
```

### System Dependencies

#### For pylibdmtx (Data Matrix):
**Ubuntu/Debian:**
```bash
sudo apt-get install libdmtx0b
```

**macOS:**
```bash
brew install libdmtx
```

#### For pyzbar (Barcode/QR):
**Ubuntu/Debian:**
```bash
sudo apt-get install libzbar0
```

**macOS:**
```bash
brew install zbar
```

### Docker Setup (for MaxiCode and PDF417)

1. Install Docker:
   - Follow instructions at https://docs.docker.com/get-docker/

2. Download ZXing JAR files:
   - Place `javase-3.5.0.jar`, `core-3.5.0.jar`, and `jcommander-1.82.jar` in the QR_Decoders directory
   - Download from: https://github.com/zxing/zxing/releases

## Quick Start

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare your image:**
   - Place your barcode/QR code image in the QR_Decoders directory
   - Update the `image_path` variable in the script you want to use

4. **Run the decoder:**
   ```bash
   python <decoder_script>.py
   ```

## Output

All decoders provide:
- **Console output:** Decoded data printed to terminal
- **Visual display:** Annotated image shown in a window
- **Saved image:** Annotated image saved to disk

## Common Issues & Troubleshooting

### Image Not Found
- Ensure the image path is correct
- Use absolute paths if relative paths don't work

### Decoding Failures
- Check image quality and resolution
- Ensure the barcode is clearly visible
- Try different lighting or contrast settings
- For Aztec codes, verify the correct number of layers

### Docker Issues (MaxiCode/PDF417)
- Ensure Docker daemon is running
- Check that JAR files are in the correct directory
- Verify file permissions for mounted volumes

### Missing Dependencies
- Run `pip install <package>` for Python packages
- Install system libraries using your package manager

## Performance Tips

1. **Image Quality:** Use high-resolution, well-lit images
2. **Preprocessing:** Consider image enhancement for poor quality images
3. **Format Selection:** Use the most specific decoder for your barcode type
4. **Batch Processing:** Modify scripts to process multiple images

## License

This project is provided as-is for educational and commercial use.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Contact

**Author:** nzizaprince

---

*Last Updated: November 2, 2025*

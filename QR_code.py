import cv2
import numpy as np
from pyzbar.pyzbar import decode

def decode_qr_code(image_path):
    """
    Decode QR code from an image file using multiple methods.
    
    Parameters:
        - image_path (str): Path to the image file containing the QR code.
    
    Returns:
        - str: Decoded data from the QR code, or None if no QR code is detected.
    """
    # Read the image
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Unable to read image at {image_path}")
        return None
    
    # Method 1: Try OpenCV QRCodeDetector
    detector = cv2.QRCodeDetector()
    data, points, _ = detector.detectAndDecode(image)
    
    if data:
        print(f"QR Code Data (OpenCV): {data}")
        if points is not None:
            points = points.astype(int)
            cv2.polylines(image, [points], True, (0, 255, 0), 2)
            # Annotate the decoded data
            x, y = points[0][0]
            cv2.putText(image, data, (x, y - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        # Display and save
        cv2.imshow("QR Code Decoded", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        output_file = "decoded_qr_code.png"
        cv2.imwrite(output_file, image)
        print(f"Annotated image saved as {output_file}")
        
        return data
    
    # Method 2: Try pyzbar as fallback
    decoded_objects = decode(image)
    
    for obj in decoded_objects:
        if obj.type == 'QRCODE':
            data = obj.data.decode("utf-8")
            print(f"QR Code Data (pyzbar): {data}")
            
            # Draw polygon around the QR code
            points = obj.polygon
            points = [(point.x, point.y) for point in points]
            cv2.polylines(image, [np.array(points, dtype=np.int32)], True, (0, 255, 0), 2)
            
            # Annotate the decoded data
            x, y = points[0]
            cv2.putText(image, data, (x, y - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Display and save
            cv2.imshow("QR Code Decoded", image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            
            output_file = "decoded_qr_code.png"
            cv2.imwrite(output_file, image)
            print(f"Annotated image saved as {output_file}")
            
            return data
    
    print("No QR code detected.")
    return None

if __name__ == "__main__":
    # Define the image path
    image_path = "qrcode.png"  # Replace with your image file
    
    try:
        decoded_data = decode_qr_code(image_path)
        if decoded_data:
            print(f"\nSuccessfully decoded QR code: {decoded_data}")
        else:
            print("\nFailed to decode QR code")
    except Exception as e:
        print(f"Decoding failed: {e}")

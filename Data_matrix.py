import cv2
from pylibdmtx.pylibdmtx import decode
import numpy as np

def decode_data_matrix(image_path):
    """
    Decode Data Matrix barcode from an image file.
    
    Parameters:
        - image_path (str): Path to the image file containing the Data Matrix code.
    
    Returns:
        - list: List of decoded data from all Data Matrix codes found in the image.
    """
    # Read the image
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Unable to read image at {image_path}")
        return []
    
    # Decode the Data Matrix codes
    decoded_objects = decode(image)
    
    results = []
    for obj in decoded_objects:
        data = obj.data.decode("utf-8")
        results.append(data)
        print(f"Data Matrix Data: {data}")
        
        # Draw a rectangle around the Data Matrix code
        rect = obj.rect
        cv2.rectangle(image, (rect.left, rect.top), 
                     (rect.left + rect.width, rect.top + rect.height), 
                     (0, 255, 0), 2)
        
        # Annotate the decoded data
        cv2.putText(image, data, (rect.left, rect.top - 10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    if results:
        # Display the annotated image
        cv2.imshow("Data Matrix Decoded", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        # Save the annotated image
        output_file = "decoded_data_matrix.png"
        cv2.imwrite(output_file, image)
        print(f"Annotated image saved as {output_file}")
    else:
        print("No Data Matrix codes detected.")
    
    return results

if __name__ == "__main__":
    # Define the image path
    image_path = "data_matrix.png"  # Replace with your image file
    
    try:
        decoded_data = decode_data_matrix(image_path)
        if decoded_data:
            print(f"\nSuccessfully decoded {len(decoded_data)} Data Matrix code(s)")
            for i, data in enumerate(decoded_data, 1):
                print(f"Code {i}: {data}")
    except Exception as e:
        print(f"Decoding failed: {e}")

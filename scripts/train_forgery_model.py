# scripts/train_forgery_model.py
import sys
import os

# Add the parent directory to the Python path to find the 'modules' package
script_dir = os.path.dirname(__file__)
project_root = os.path.abspath(os.path.join(script_dir, '..'))
sys.path.append(project_root)

from modules.forgery_detection import train_forgery_model

if __name__ == "__main__":
    print("Starting the training process for the Forgery Detection Model...")

    # This path is set based on your confirmed dataset location.
    dataset_path = r"C:\Users\chinn\Downloads\MASK-RCNN-Dataset-master\MASK-RCNN-Dataset-master" 

    # Define training parameters
    epochs = 35 # You can adjust this number
    batch_size = 16 # You can adjust this number

    print(f"Dataset path: {dataset_path}")
    print(f"Epochs: {epochs}")
    print(f"Batch Size: {batch_size}")

    # Call the training function from modules/forgery_detection.py
    train_forgery_model(dataset_root_path=dataset_path, epochs=epochs, batch_size=batch_size)

    print("\nTraining process finished.")
    print(f"Your trained model should now be saved at: {os.path.join(project_root, 'models', 'forgery_detection_model.h5')}")
    print("You can now run main.py with sample documents to test forgery detection.")

import cv2
import matplotlib.pyplot as plt
import os
import numpy as np
from pathlib import Path

# ============ CONFIGURATION ============
INPUT_DIR = "input_images"
OUTPUT_DIR = "output_edges"
LOW_THRESHOLD = 100
HIGH_THRESHOLD = 200
KERNEL_SIZE = 5
# =======================================

# Create output directory
Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)


def show_all_in_one_window():
    """
    Show ALL results in ONE window - BEST OPTION!
    No closing windows repeatedly
    """
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.JPG')
    image_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(image_extensions)]

    if not image_files:
        print(" No images found in 'input_images/' folder!")
        return

    print(f"Found {len(image_files)} images")
    print("Processing...")

    # Process all images
    results = []
    for image_file in image_files:
        input_path = os.path.join(INPUT_DIR, image_file)
        img = cv2.imread(input_path, 0)
        if img is not None:
            blurred = cv2.GaussianBlur(img, (KERNEL_SIZE, KERNEL_SIZE), 0)
            edges = cv2.Canny(blurred, LOW_THRESHOLD, HIGH_THRESHOLD)
            results.append((image_file, img, edges))

            # Save edge image
            output_path = os.path.join(OUTPUT_DIR, f"edges_{image_file}")
            cv2.imwrite(output_path, edges)

    if not results:
        print(" No valid images found!")
        return

        # Display all in grid
    num_images = len(results)
    cols = 3
    rows = (num_images + cols - 1) // cols

    plt.figure(figsize=(16, 4 * rows))

    for i, (image_file, img, edges) in enumerate(results):
        # Original image
        plt.subplot(rows, cols * 2, i * 2 + 1)
        plt.imshow(img, cmap='gray')
        plt.title(f'Original: {image_file}', fontsize=9)
        plt.axis('off')

        # Edge detected image
        plt.subplot(rows, cols * 2, i * 2 + 2)
        plt.imshow(edges, cmap='gray')
        plt.title(f'Edges: {image_file}', fontsize=9)
        plt.axis('off')

    plt.suptitle(f"Canny Edge Detection Results ({num_images} images)", fontsize=14)
    plt.tight_layout()
    plt.show()

    print(f"\n COMPLETED!")
    print(f"Processed {len(results)} images")
    print(f"Edge images saved in: {OUTPUT_DIR}/")


def process_one_by_one():
    """
    Process and show images one by one
    Click X on each window to continue
    """
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.JPG')
    image_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(image_extensions)]

    if not image_files:
        print("No images found in 'input_images/' folder!")
        return

    print(f"Found {len(image_files)} images")
    print("Instructions: CLICK THE 'X' on each window to see next image")
    print("-" * 5)

    for i, image_file in enumerate(image_files, 1):
        input_path = os.path.join(INPUT_DIR, image_file)
        output_path = os.path.join(OUTPUT_DIR, f"edges_{image_file}")

        print(f"\n[{i}/{len(image_files)}] Processing: {image_file}")

        # Read and process image
        img = cv2.imread(input_path, 0)
        if img is None:
            print(f"   Failed to load")
            continue

        blurred = cv2.GaussianBlur(img, (KERNEL_SIZE, KERNEL_SIZE), 0)
        edges = cv2.Canny(blurred, LOW_THRESHOLD, HIGH_THRESHOLD)

        # Save edge image
        cv2.imwrite(output_path, edges)
        print(f"   Saved: {output_path}")

        # Display
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

        ax1.imshow(img, cmap='gray')
        ax1.set_title(f'Original: {image_file}', fontsize=10)
        ax1.axis('off')

        ax2.imshow(edges, cmap='gray')
        ax2.set_title(f'Canny Edges', fontsize=10)
        ax2.axis('off')

        plt.suptitle(f'Edge Detection - Image {i}/{len(image_files)}', fontsize=12)
        plt.tight_layout()
        plt.show()

    print("\n" + "=" * 5)
    print(f" COMPLETED! Processed {len(image_files)} images")
    print(f" Edge images saved in: {OUTPUT_DIR}/")
    print("=" * 5)


def save_only_no_display():
    """
    Just save edge images - no display at all (fastest)
    """
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.JPG')
    image_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(image_extensions)]

    if not image_files:
        print(" No images found in 'input_images/' folder!")
        return

    print(f" Processing {len(image_files)} images...")
    print("-" * 40)

    count = 0
    for image_file in image_files:
        input_path = os.path.join(INPUT_DIR, image_file)
        img = cv2.imread(input_path, 0)

        if img is not None:
            blurred = cv2.GaussianBlur(img, (KERNEL_SIZE, KERNEL_SIZE), 0)
            edges = cv2.Canny(blurred, LOW_THRESHOLD, HIGH_THRESHOLD)
            output_path = os.path.join(OUTPUT_DIR, f"edges_{image_file}")
            cv2.imwrite(output_path, edges)
            print(f"    {image_file}")
            count += 1
        else:
            print(f"    {image_file} (failed to load)")

    print("-" * 4)
    print(f" COMPLETED! Processed {count}/{len(image_files)} images")
    print(f" Saved to: {OUTPUT_DIR}/")

    # ============ MAIN PROGRAM ============
    # FIXED: Correct underscores (two before and after)


if __name__ == "__main__":

    print("\n" + "=" * 5)
    print(" CANNY EDGE DETECTION PROGRAM")
    print("=" * 5)
    print("\n Your images should be in: 'input_images/' folder")

    # Count images safely
    try:
        image_count = len([f for f in os.listdir(INPUT_DIR) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        print(f" Found {image_count} images")
    except:
        print(f" Could not find folder '{INPUT_DIR}/'")
print("\nChoose an option:")
print("=" * 5)
print("1. Show ALL images in ONE window (BEST - recommended)")
print("2. Show images ONE BY ONE (click X to continue)")
print("3. Process and SAVE only (no display - fastest)")
print("=" * 5)
choice = input("\n Enter choice (1/2/3): ")
if choice == "1":
    show_all_in_one_window()
elif choice == "2":
    process_one_by_one()
elif choice == "3":
    save_only_no_display()
else:
    print(" Invalid choice! Please enter 1, 2, or 3")

import cv2
import os

def prepare_dataset(input_path, output_path, limit=100): 
    os.makedirs(output_path, exist_ok=True)

    for emotion in os.listdir(input_path):
        in_folder = os.path.join(input_path, emotion)
        out_folder = os.path.join(output_path, emotion)

        if not os.path.isdir(in_folder):
            continue

        os.makedirs(out_folder, exist_ok=True)
        count = 0
        print(f"Processing {emotion}...")

        files = os.listdir(in_folder)[:limit] 

        for file in files:
            img_path = os.path.join(in_folder, file)

            img = cv2.imread(img_path)
            if img is None:
                continue

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            gray = cv2.resize(gray, (200, 200))

            cv2.imwrite(os.path.join(out_folder, f"{emotion}_{count}.jpg"), gray)
            count += 1

        print(f"{emotion}: {count} images done")

    print("Dataset ready!")


if __name__ == "__main__":
    prepare_dataset("images/train", "processed_dataset", limit=100)
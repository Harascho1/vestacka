import csv
import os

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset


class MNISTDataset(Dataset):
    def __init__(self, images_dir, labels_csv):
        images = []
        labels = []

        with open(labels_csv, newline="") as f:
            reader = csv.DictReader(f)          
            for row in reader:
                path = os.path.join(images_dir, row["image_name"])

                with Image.open(path) as img:
                    images.append(np.array(img.convert("L")))   

                labels.append(int(row["label"]))

        images = np.stack(images)

        self.images = torch.tensor(images, dtype=torch.float32) / 255.0

        self.labels = torch.tensor(labels, dtype=torch.long)

    def __len__(self):
        return len(self.images)

    def __getitem__(self, idx):
        return self.images[idx], self.labels[idx]


if __name__ == "__main__":
    ds = MNISTDataset("dataset/test", "dataset/test_labels.csv")
    print("Number of samples:", len(ds))
    x, y = ds[0]
    print("Image shape:", x.shape, "| min:", x.min().item(), "| max:", x.max().item())
    print("Label:", y.item())

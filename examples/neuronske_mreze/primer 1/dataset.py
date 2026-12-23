import pandas as pd
import torch
from torch.utils.data import Dataset


class CarDataset(Dataset):
    def __init__(self, csv_path):
        df = pd.read_csv(csv_path)

        target = df["Selling_Price"]
        features = df.drop(columns=["Selling_Price"])

        self.x = torch.tensor(features.values, dtype=torch.float32)
        self.y = torch.tensor(target.values, dtype=torch.float32).unsqueeze(1)

    def __len__(self):
        return len(self.x)

    def __getitem__(self, idx):
        return self.x[idx], self.y[idx]


if __name__ == "__main__":
    ds = CarDataset("data/train.csv")
    print("Number of samples:", len(ds))
    x, y = ds[0]
    print("First sample features:", x)
    print("First sample target:  ", y)

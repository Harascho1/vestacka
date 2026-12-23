import copy

import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from dataset import CarDataset
from models import Model1


def train_one_epoch(
    model: nn.Module,
    loader: DataLoader,
    loss_fn: nn.MSELoss,
    optimizer: torch.optim.SGD,
):
    model.train()
    total_loss = 0.0

    for x, y in loader:
        prediction = model(x)
        loss = loss_fn(prediction, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss = loss.item()

    return total_loss


def evaluate(model: nn.Module, loader: DataLoader, loss_fn: nn.MSELoss):
    model.eval()
    total_loss = 0.0

    with torch.no_grad():
        for x, y in loader:
            prediction = model(x)
            loss = loss_fn(prediction, y)
            total_loss = loss.item()

    return total_loss


def train(
    model: nn.Module, train_path: str, val_path: str, epochs: int, learning_rate: float
):
    train_set = CarDataset(train_path) #Inicijalizacija trening skupa podataka
    val_set = CarDataset(val_path) #Inicijalizacija validacionog skupa podataka

    train_loader = DataLoader(train_set, batch_size=len(train_set), shuffle=True)
    val_loader = DataLoader(val_set, batch_size=len(val_set), shuffle=False)

    loss_fn = nn.MSELoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)
    best_val_loss = 9999999999
    best_model = None
    for epoch in range(1, epochs + 1):
        train_loss = train_one_epoch(model, train_loader, loss_fn, optimizer)
        val_loss = evaluate(model, val_loader, loss_fn)

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_model = copy.deepcopy(model)
            print(f"New best validation loss: {best_val_loss}")

        if epoch == 1 or epoch % 100 == 0:
            print(
                f"Epoch {epoch:5d} | train MSE: {train_loss:10.4f} | val MSE: {val_loss:10.4f}"
            )

    return model, best_model


def test(model, test_path):
    test_set = CarDataset(test_path)
    test_loader = DataLoader(test_set, batch_size=len(test_set), shuffle=False)
    mse = evaluate(model, test_loader, nn.MSELoss())
    print(f"Test MSE: {mse:.4f}")
    return mse


if __name__ == "__main__":
    torch.manual_seed(43) #Da bi bilo ponovljivo

    EPOCHS = 100000 #Broj prolaska kroz skup podataka

    model = Model1() #Inicijalizacija modela
    learning_rate = 1e-4 #Stopa učenja
    last_model, best_model = train(
        model, "dataset/train.csv", "dataset/val.csv", EPOCHS, learning_rate
    ) #Trening metoda
    test(best_model, "dataset/test.csv") #Metoda za evaluaciju

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, random_split

from dataset import MNISTDataset
from model import Model1


def train_one_epoch(model, loader, loss_fn, optimizer, device):
    model.train()
    total_loss = 0.0
    correct = 0

    for x, y in loader:
        x, y = x.to(device), y.to(device) #d 

        logits = model(x)
        loss = loss_fn(logits, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * len(x)
        correct += (logits.argmax(dim=1) == y).sum().item()

    n = len(loader.dataset)
    return total_loss / n, correct / n


def evaluate(model, loader, loss_fn, device):
    model.eval()
    total_loss = 0.0
    correct = 0

    with torch.no_grad():
        for x, y in loader:
            x, y = x.to(device), y.to(device)

            logits = model(x)
            loss = loss_fn(logits, y)

            total_loss += loss.item() * len(x)
            correct += (logits.argmax(dim=1) == y).sum().item()

    n = len(loader.dataset)
    return total_loss / n, correct / n


if __name__ == "__main__":
    torch.manual_seed(43)

    EPOCHS = 50
    BATCH_SIZE = 128
    LEARNING_RATE = 1e-3
    VAL_SIZE = 5000

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("Using device:", device)

    full_train = MNISTDataset("dataset/train", "dataset/train_labels.csv")
    test_set = MNISTDataset("dataset/test", "dataset/test_labels.csv")

    train_set, val_set = random_split(
        full_train, [len(full_train) - VAL_SIZE, VAL_SIZE]
    )

    train_loader = DataLoader(train_set, batch_size=BATCH_SIZE, shuffle=True)
    val_loader = DataLoader(val_set, batch_size=BATCH_SIZE, shuffle=False)
    test_loader = DataLoader(test_set, batch_size=BATCH_SIZE, shuffle=False)

    model = Model1().to(device)
    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=LEARNING_RATE)

    for epoch in range(1, EPOCHS + 1):
        train_loss, train_acc = train_one_epoch(
            model, train_loader, loss_fn, optimizer, device
        )
        val_loss, val_acc = evaluate(model, val_loader, loss_fn, device)
        print(
            f"Epoch {epoch:2d} | train loss {train_loss:.4f}, acc {train_acc:.4f} "
            f"| val loss {val_loss:.4f}, acc {val_acc:.4f}"
        )

    test_loss, test_acc = evaluate(model, test_loader, loss_fn, device)
    print(f"Test loss {test_loss:.4f} | Test accuracy {test_acc:.4f}")
    torch.save(model.state_dict(), "last.pt")

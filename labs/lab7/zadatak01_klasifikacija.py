"""Lab vežba 7 – Zadatak 1: klasifikacija, kardiovaskularne bolesti

Neuronska mreža na osnovu 11 podataka o osobi (heart.csv, 918 redova) predviđa kolonu
HeartDisease: 0 je zdrava osoba, a 1 osoba sa bolešću ili visokim rizikom.

Izmena koda sa vežbi (NM): skup podataka, modeli i train su iz primera 1 (str. 41-55 i
examples/neuronske_mreze/primer 1), a tačnost i CrossEntropyLoss iz primera 2 (str. 66-71).
Predobrada: tekstualne kolone postaju brojevi 0, 1, 2, ... (kodiraj). Podaci se izmešaju i dele
0,7 : 0,15 : 0,15 (podeli). Nula u kolonama RestingBP i Cholesterol znači da vrednost nije
izmerena, pa je menja medijana (popuni_nule). Numeričke kolone se svode na opseg [0, 1]
(normalizuj). Poslednja dva koraka rade se za svaki skup nezavisno (NM str. 40).
Modeli: Model1 je mreža 11-64-32-2, Model2 dodaje dropout, Model3 inicijalizaciju težina, a
Model4 normalizaciju paketa.
Obučavanje: CrossEntropyLoss, SGD, stopa učenja 0,05, 200 epoha, paketi od 32 reda. Čuva se
model iz epohe sa najmanjom greškom na validacionom skupu, i samo on se proverava na test
skupu. Najbolji model je onaj sa najvećom tačnošću na test skupu, a kad su tačnosti iste, onaj
sa manjom greškom.

Napomena: tekst vežbe u naslovu ima „Laboratorijska vežba 5”, ali je ovo sedma vežba.
Pokreće se iz korena repoa, jer je putanja do heart.csv relativna.
"""

import copy

import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader


class HeartDataset(Dataset):
    def __init__(self, df):
        target = df["HeartDisease"]
        features = df.drop(columns=["HeartDisease"])

        self.x = torch.tensor(features.values, dtype=torch.float32)
        self.y = torch.tensor(target.values, dtype=torch.long)

    def __len__(self):
        return len(self.x)

    def __getitem__(self, idx):
        return self.x[idx], self.y[idx]


class Model1(nn.Module):
    def __init__(self, num_features, hidden_1=64, hidden_2=32):
        super().__init__()
        self.fc1 = nn.Linear(num_features, hidden_1)
        self.fc2 = nn.Linear(hidden_1, hidden_2)
        self.fc3 = nn.Linear(hidden_2, 2)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)
        return x


# Model1 + Dropout
class Model2(nn.Module):
    def __init__(self, num_features, hidden_1=64, hidden_2=32, dropout_p=0.2):
        super().__init__()
        self.fc1 = nn.Linear(num_features, hidden_1)
        self.fc2 = nn.Linear(hidden_1, hidden_2)
        self.fc3 = nn.Linear(hidden_2, 2)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(p=dropout_p)

    def forward(self, x):
        x = self.dropout(self.relu(self.fc1(x)))
        x = self.dropout(self.relu(self.fc2(x)))
        x = self.fc3(x)
        return x


# Model2 + inicijalizacija težina
class Model3(nn.Module):
    def __init__(self, num_features, hidden_1=64, hidden_2=32, dropout_p=0.2):
        super().__init__()
        self.fc1 = nn.Linear(num_features, hidden_1)
        self.fc2 = nn.Linear(hidden_1, hidden_2)
        self.fc3 = nn.Linear(hidden_2, 2)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(p=dropout_p)

        self._init_weights()

    def _init_weights(self):
        for layer in [self.fc1, self.fc2, self.fc3]:
            nn.init.kaiming_normal_(layer.weight, nonlinearity="relu")
            nn.init.zeros_(layer.bias)

    def forward(self, x):
        x = self.dropout(self.relu(self.fc1(x)))
        x = self.dropout(self.relu(self.fc2(x)))
        x = self.fc3(x)
        return x


# Model3 + normalizacija paketa (BatchNorm)
class Model4(nn.Module):
    def __init__(self, num_features, hidden_1=64, hidden_2=32, dropout_p=0.2):
        super().__init__()
        self.fc1 = nn.Linear(num_features, hidden_1)
        self.bn1 = nn.BatchNorm1d(hidden_1)
        self.fc2 = nn.Linear(hidden_1, hidden_2)
        self.bn2 = nn.BatchNorm1d(hidden_2)
        self.fc3 = nn.Linear(hidden_2, 2)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(p=dropout_p)

        self._init_weights()

    def _init_weights(self):
        for layer in [self.fc1, self.fc2, self.fc3]:
            nn.init.kaiming_normal_(layer.weight, nonlinearity="relu")
            nn.init.zeros_(layer.bias)

    def forward(self, x):
        x = self.dropout(self.relu(self.bn1(self.fc1(x))))
        x = self.dropout(self.relu(self.bn2(self.fc2(x))))
        x = self.fc3(x)
        return x


def kodiraj(df, mape):
    return df.assign(**{kolona: df[kolona].map(mapa) for kolona, mapa in mape.items()})


def podeli(df, seed):
    izmesano = df.sample(frac=1, random_state=seed)
    kraj_train = int(0.7 * len(df))
    kraj_val = int(0.85 * len(df))
    return izmesano[:kraj_train], izmesano[kraj_train:kraj_val], izmesano[kraj_val:]


def popuni_nule(df, kolone):
    return df.assign(**{kolona: df[kolona].mask(df[kolona] == 0,
                                                df[kolona][df[kolona] != 0].median())
                        for kolona in kolone})


def normalizuj(df, kolone):
    return df.assign(**{kolona: (df[kolona] - df[kolona].min())
                        / (df[kolona].max() - df[kolona].min()) for kolona in kolone})


def pripremi_podatke(csv_path, seed):
    mape = {"Sex": {"F": 0, "M": 1},
            "ChestPainType": {"ASY": 0, "NAP": 1, "ATA": 2, "TA": 3},
            "RestingECG": {"Normal": 0, "ST": 1, "LVH": 2},
            "ExerciseAngina": {"N": 0, "Y": 1},
            "ST_Slope": {"Down": 0, "Flat": 1, "Up": 2}}
    numericke = ["Age", "RestingBP", "Cholesterol", "MaxHR", "Oldpeak"]
    df = kodiraj(pd.read_csv(csv_path), mape)
    return [HeartDataset(normalizuj(popuni_nule(skup, ["RestingBP", "Cholesterol"]), numericke))
            for skup in podeli(df, seed)]


def train_one_epoch(model, loader, loss_fn, optimizer):
    model.train()
    total_loss = 0.0

    for x, y in loader:
        logits = model(x)
        loss = loss_fn(logits, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * len(x)

    return total_loss / len(loader.dataset)


def evaluate(model, loader, loss_fn):
    model.eval()
    total_loss = 0.0
    correct = 0

    with torch.no_grad():
        for x, y in loader:
            logits = model(x)
            total_loss += loss_fn(logits, y).item() * len(x)
            correct += (logits.argmax(dim=1) == y).sum().item()

    n = len(loader.dataset)
    return total_loss / n, correct / n


def train(model, train_set, val_set, epochs, learning_rate, batch_size=32):
    train_loader = DataLoader(train_set, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_set, batch_size=len(val_set), shuffle=False)

    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)
    best_val_loss = float("inf")
    best_model = None
    best_epoch = None

    for epoch in range(1, epochs + 1):
        train_loss = train_one_epoch(model, train_loader, loss_fn, optimizer)
        val_loss, val_acc = evaluate(model, val_loader, loss_fn)
        print(f"Epoha {epoch:3} | train greška: {train_loss:.4f}"
              f" | val greška: {val_loss:.4f} | val tačnost: {val_acc:.4f}")

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_model = copy.deepcopy(model)
            best_epoch = epoch

    return best_model, best_epoch


def test(model, test_set):
    test_loader = DataLoader(test_set, batch_size=len(test_set), shuffle=False)
    return evaluate(model, test_loader, nn.CrossEntropyLoss())


if __name__ == "__main__":
    train_set, val_set, test_set = pripremi_podatke("docs/refs/lab/heart.csv", 43)
    print(f"Trening: {len(train_set)}, validacioni: {len(val_set)}, test: {len(test_set)}")
    num_features = train_set.x.shape[1]

    rezultati = list()
    for klasa in [Model1, Model2, Model3, Model4]:
        ime = klasa.__name__
        print(f"\n{ime}")
        torch.manual_seed(43)
        best_model, best_epoch = train(klasa(num_features), train_set, val_set, 200, 0.05)
        torch.save(best_model.state_dict(), f"labs/lab7/zadatak01_{ime}.pt")
        test_loss, test_acc = test(best_model, test_set)
        rezultati.append((ime, best_epoch, test_loss, test_acc))

    print("\nRezultati sačuvanih modela na test skupu")
    for ime, best_epoch, test_loss, test_acc in rezultati:
        print(f"{ime} (epoha {best_epoch:3}) | greška: {test_loss:.4f} | tačnost: {test_acc:.4f}")
    najbolji = max(rezultati, key=lambda r: (r[3], -r[2]))
    print(f"Najbolji model: {najbolji[0]}, tačnost {najbolji[3]:.2%}")

"""Lab vežba 7 – Zadatak 2: regresija, uspeh studenta na ispitu

Neuronska mreža na osnovu 14 podataka o životnim navikama studenta (student.csv, 1000 redova)
predviđa kolonu exam_score, broj poena na završnom ispitu (0-100).

Izmena koda sa vežbi (NM): skup podataka, modeli, train i test su iz primera 1 (str. 41-55 i
examples/neuronske_mreze/primer 1), a greška po epohi preko više paketa iz primera 2 (str.
69-71).
Predobrada: student_id se izbacuje, jer je samo oznaka reda. Tekstualne kolone postaju brojevi
0, 1, 2, ... (kodiraj), a gde postoji prirodan redosled (Poor, Fair, Good), brojevi ga prate.
Podaci se izmešaju i dele 0,7 : 0,15 : 0,15 (podeli). Numeričke kolone se svode na opseg [0,
1], za svaki skup nezavisno (normalizuj, NM str. 40). Ciljna kolona se ne menja.
Modeli: Model1 je mreža 14-64-32-1, Model2 dodaje dropout, Model3 inicijalizaciju težina, a
Model4 normalizaciju paketa.
Obučavanje: MSELoss, SGD, stopa učenja 1e-4, 200 epoha, paketi od 32 reda. Čuva se model iz
epohe sa najmanjom greškom na validacionom skupu, i samo on se proverava na test skupu.
Najbolji model je onaj sa najmanjom srednjom kvadratnom greškom (MSE) na test skupu. RMSE je
koren te greške, u poenima.

Napomena: „None” u koloni parental_education_level je vrednost, a ne podatak koji nedostaje, pa
se fajl čita sa keep_default_na=False (pandas bi inače od njega napravio NaN).
Napomena: nezavisna normalizacija je urađena jer je traži slajd 40, ali povećava grešku.
Najveći study_hours_per_day nije isti u sva tri skupa, pa isti broj sati posle normalizacije
nije ista vrednost. Sa min i max iz trening skupa greška manje zavisi od podele podataka.
Napomena: tekst vežbe u naslovu ima „Laboratorijska vežba 5”, ali je ovo sedma vežba.
Pokreće se iz korena repoa, jer je putanja do student.csv relativna.
"""

import copy

import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader


class StudentDataset(Dataset):
    def __init__(self, df):
        target = df["exam_score"]
        features = df.drop(columns=["exam_score"])

        self.x = torch.tensor(features.values, dtype=torch.float32)
        self.y = torch.tensor(target.values, dtype=torch.float32).unsqueeze(1)

    def __len__(self):
        return len(self.x)

    def __getitem__(self, idx):
        return self.x[idx], self.y[idx]


class Model1(nn.Module):
    def __init__(self, num_features, hidden_1=64, hidden_2=32):
        super().__init__()
        self.fc1 = nn.Linear(num_features, hidden_1)
        self.fc2 = nn.Linear(hidden_1, hidden_2)
        self.fc3 = nn.Linear(hidden_2, 1)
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
        self.fc3 = nn.Linear(hidden_2, 1)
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
        self.fc3 = nn.Linear(hidden_2, 1)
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
        self.fc3 = nn.Linear(hidden_2, 1)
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


def normalizuj(df, kolone):
    return df.assign(**{kolona: (df[kolona] - df[kolona].min())
                        / (df[kolona].max() - df[kolona].min()) for kolona in kolone})


def pripremi_podatke(csv_path, seed):
    mape = {"gender": {"Female": 0, "Male": 1, "Other": 2},
            "part_time_job": {"No": 0, "Yes": 1},
            "diet_quality": {"Poor": 0, "Fair": 1, "Good": 2},
            "parental_education_level": {"None": 0, "High School": 1, "Bachelor": 2, "Master": 3},
            "internet_quality": {"Poor": 0, "Average": 1, "Good": 2},
            "extracurricular_participation": {"No": 0, "Yes": 1}}
    numericke = ["age", "study_hours_per_day", "social_media_hours", "netflix_hours",
                 "attendance_percentage", "sleep_hours", "exercise_frequency",
                 "mental_health_rating"]
    df = pd.read_csv(csv_path, keep_default_na=False).drop(columns=["student_id"])
    return [StudentDataset(normalizuj(skup, numericke)) for skup in podeli(kodiraj(df, mape), seed)]


def train_one_epoch(model, loader, loss_fn, optimizer):
    model.train()
    total_loss = 0.0

    for x, y in loader:
        prediction = model(x)
        loss = loss_fn(prediction, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * len(x)

    return total_loss / len(loader.dataset)


def evaluate(model, loader, loss_fn):
    model.eval()
    total_loss = 0.0

    with torch.no_grad():
        for x, y in loader:
            prediction = model(x)
            total_loss += loss_fn(prediction, y).item() * len(x)

    return total_loss / len(loader.dataset)


def train(model, train_set, val_set, epochs, learning_rate, batch_size=32):
    train_loader = DataLoader(train_set, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_set, batch_size=len(val_set), shuffle=False)

    loss_fn = nn.MSELoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)
    best_val_loss = float("inf")
    best_model = None
    best_epoch = None

    for epoch in range(1, epochs + 1):
        train_loss = train_one_epoch(model, train_loader, loss_fn, optimizer)
        val_loss = evaluate(model, val_loader, loss_fn)
        print(f"Epoha {epoch:3} | train MSE: {train_loss:9.4f} | val MSE: {val_loss:9.4f}")

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_model = copy.deepcopy(model)
            best_epoch = epoch

    return best_model, best_epoch


def test(model, test_set):
    test_loader = DataLoader(test_set, batch_size=len(test_set), shuffle=False)
    return evaluate(model, test_loader, nn.MSELoss())


if __name__ == "__main__":
    train_set, val_set, test_set = pripremi_podatke("docs/refs/lab/student.csv", 43)
    print(f"Trening: {len(train_set)}, validacioni: {len(val_set)}, test: {len(test_set)}")
    num_features = train_set.x.shape[1]

    rezultati = list()
    for klasa in [Model1, Model2, Model3, Model4]:
        ime = klasa.__name__
        print(f"\n{ime}")
        torch.manual_seed(43)
        best_model, best_epoch = train(klasa(num_features), train_set, val_set, 200, 1e-4)
        torch.save(best_model.state_dict(), f"labs/lab7/zadatak02_{ime}.pt")
        rezultati.append((ime, best_epoch, test(best_model, test_set)))

    print("\nRezultati sačuvanih modela na test skupu")
    for ime, best_epoch, mse in rezultati:
        print(f"{ime} (epoha {best_epoch:3}) | MSE: {mse:.4f} | RMSE: {mse ** 0.5:.2f} poena")
    najbolji = min(rezultati, key=lambda r: r[2])
    print(f"Najbolji model: {najbolji[0]}, MSE {najbolji[2]:.4f}")

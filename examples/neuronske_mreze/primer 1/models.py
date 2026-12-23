import torch.nn as nn

NUM_FEATURES = 7
HIDDEN_1 = 64
HIDDEN_2 = 32


# Model 1
class Model1(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(NUM_FEATURES, HIDDEN_1)
        self.fc2 = nn.Linear(HIDDEN_1, HIDDEN_2)
        self.fc3 = nn.Linear(HIDDEN_2, 1)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)
        return x


# Model 2: Model1 + Dropout
class Model2(nn.Module):
    def __init__(self, dropout_p=0.2):
        super().__init__()
        self.fc1 = nn.Linear(NUM_FEATURES, HIDDEN_1)
        self.fc2 = nn.Linear(HIDDEN_1, HIDDEN_2)
        self.fc3 = nn.Linear(HIDDEN_2, 1)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(p=dropout_p)

    def forward(self, x):
        x = self.dropout(self.relu(self.fc1(x)))
        x = self.dropout(self.relu(self.fc2(x)))
        x = self.fc3(x)
        return x


# Model 3: Model2 + initialization
class Model3(nn.Module):
    def __init__(self, dropout_p=0.2):
        super().__init__()
        self.fc1 = nn.Linear(NUM_FEATURES, HIDDEN_1)
        self.fc2 = nn.Linear(HIDDEN_1, HIDDEN_2)
        self.fc3 = nn.Linear(HIDDEN_2, 1)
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


# Model 4: Model3 + normalization
class Model4(nn.Module):
    def __init__(self, dropout_p=0.2):
        super().__init__()
        # self.bn_input = nn.BatchNorm1d(NUM_FEATURES)

        self.fc1 = nn.Linear(NUM_FEATURES, HIDDEN_1)
        self.bn1 = nn.BatchNorm1d(HIDDEN_1)

        self.fc2 = nn.Linear(HIDDEN_1, HIDDEN_2)
        self.bn2 = nn.BatchNorm1d(HIDDEN_2)

        self.fc3 = nn.Linear(HIDDEN_2, 1)

        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(p=dropout_p)

        self._init_weights()

    def _init_weights(self):
        for layer in [self.fc1, self.fc2, self.fc3]:
            nn.init.kaiming_normal_(layer.weight, nonlinearity="relu")
            nn.init.zeros_(layer.bias)

    def forward(self, x):
        # x = self.bn_input(x)
        x = self.dropout(self.relu(self.bn1(self.fc1(x))))
        x = self.dropout(self.relu(self.bn2(self.fc2(x))))
        x = self.fc3(x)
        return x

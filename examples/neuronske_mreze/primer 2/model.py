import torch.nn as nn


class Model1(nn.Module):
    def __init__(self):
        super().__init__()
        self.flatten = nn.Flatten() #(batch, 28, 28) -> (batch, 784)
        self.fc1 = nn.Linear(28 * 28, 256)
        self.fc2 = nn.Linear(256, 128)
        self.fc3 = nn.Linear(128, 10)        
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.flatten(x)
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)    
        return x          

import torch
import torch.nn as nn
from config import LABELS

class TextClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(768, len(LABELS))

    def forward(self, x):
        return self.fc(x)

model = TextClassifier()
model.eval()

def predict(embedding: torch.Tensor) -> str:
    with torch.no_grad():
        logits = model(embedding)
        idx = torch.argmax(logits, dim=1).item()
    return LABELS[idx]

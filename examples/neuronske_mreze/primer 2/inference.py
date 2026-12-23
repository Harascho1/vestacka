import numpy as np
from PIL import Image
import torch

from model import Model1

IMAGE_SIZE = 28


def predict_digit(image_path, model_path):
    image = Image.open(image_path)
    image = image.resize((IMAGE_SIZE, IMAGE_SIZE))
    # image.save("resized.png")
    image = np.array(image.convert("L"))
    image = torch.tensor(image, dtype=torch.float32)
    print(image.shape)

    device = "cuda" if torch.cuda.is_available() else "cpu"

    model = Model1().to(device)
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()


    x = image.unsqueeze(0).to(device)

    with torch.no_grad():
        logits = model(x)
        probabilities = torch.softmax(logits, dim=1)[0]

    digit = int(probabilities.argmax())
    return digit, float(probabilities[digit])


if __name__ == "__main__":
    digit, confidence = predict_digit(
        image_path="8.jpg",
        model_path="last.pt",
    )
    print(f"Predicted digit: {digit} (confidence {confidence:.1%})")

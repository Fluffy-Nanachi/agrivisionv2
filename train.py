import os
import torch
import numpy as np
import joblib
import json
from torch.utils.data import DataLoader
from torchvision import transforms
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

from dataset import RiceDataset
from model import get_feature_extractor

if __name__ == "__main__":
    
    # ─── DEVICE ─────────────────────────────
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Using:", device)

    # ─── PATHS ──────────────────────────────
    TRAIN_PATH = "dataset/Rice_Leaf_Diease/Rice_Leaf_Diease/train"
    TEST_PATH  = "dataset/Rice_Leaf_Diease/Rice_Leaf_Diease/test"

    # ─── TRANSFORMS ─────────────────────────
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406],
                             [0.229, 0.224, 0.225])
    ])

    # ─── LOAD DATA ──────────────────────────
    train_dataset = RiceDataset(TRAIN_PATH, transform)
    test_dataset  = RiceDataset(TEST_PATH, transform)

    train_loader = DataLoader(
        train_dataset,
        batch_size=64,
        shuffle=True,
        num_workers=4,
        pin_memory=True
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=64,
        num_workers=4,
        pin_memory=True
    )

    print("Train:", len(train_dataset))
    print("Test :", len(test_dataset))
    print("Classes:", train_dataset.class_names)

    # ─── MODEL ──────────────────────────────
    resnet = get_feature_extractor(device)

    # ─── FEATURE EXTRACTION ─────────────────
    def extract(loader):
        X, y = [], []
        with torch.no_grad():
            for i, (imgs, labels) in enumerate(loader):
                if i % 20 == 0:
                    print(f"Processing batch {i}/{len(loader)}")

                imgs = imgs.to(device)
                feats = resnet(imgs)

                X.append(feats.cpu().numpy())
                y.append(labels.numpy())

        return np.vstack(X), np.hstack(y)

    print("Extracting features...")
    X_train, y_train = extract(train_loader)
    X_test, y_test   = extract(test_loader)

    print("Feature shape:", X_train.shape)

    # ─── TRAIN SVM ──────────────────────────
    print("Training SVM...")
    svm = SVC(kernel='rbf', probability=True)
    svm.fit(X_train, y_train)

    # ─── EVALUATE ───────────────────────────
    preds = svm.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Accuracy: {acc*100:.2f}%")

    # ─── SAVE ───────────────────────────────
    os.makedirs("models", exist_ok=True)

    joblib.dump(svm, "models/svm_model.pkl")
    torch.save(resnet.state_dict(), "models/resnet.pth")

    import json
    with open("models/classes.json", "w") as f:
        json.dump(train_dataset.class_names, f)

    print("✅ Models + classes saved!")
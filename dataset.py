import os
from PIL import Image
from torch.utils.data import Dataset

class RiceDataset(Dataset):
    def __init__(self, root_dir, transform=None):
        self.images = []
        self.labels = []
        self.transform = transform
        self.class_names = sorted(os.listdir(root_dir))

        for label, class_name in enumerate(self.class_names):
            class_path = os.path.join(root_dir, class_name)
            if os.path.isdir(class_path):
                for img in os.listdir(class_path):
                    self.images.append(os.path.join(class_path, img))
                    self.labels.append(label)

    def __len__(self):
        return len(self.images)

    def __getitem__(self, idx):
        image = Image.open(self.images[idx]).convert("RGB")
        label = self.labels[idx]

        if self.transform:
            image = self.transform(image)

        return image, label
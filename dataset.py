from pathlib import Path

from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms


def create_dataloaders(
    data_dir: str,
    batch_size: int = 16,
    train_ratio: float = 0.8,
):
    """
    使用 ImageFolder 创建训练 / 验证 DataLoader。
    data_dir 目录下应为:
      data_dir/
        black/
        non_black/
    """
    root = Path(data_dir)
    transform = transforms.Compose(
        [
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225],
            ),
        ]
    )

    dataset = datasets.ImageFolder(root, transform=transform)
    train_size = int(train_ratio * len(dataset))
    val_size = len(dataset) - train_size
    train_ds, val_ds = random_split(dataset, [train_size, val_size])

    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=batch_size, shuffle=False)

    return train_loader, val_loader, dataset.classes




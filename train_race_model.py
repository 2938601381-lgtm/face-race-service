import os
from pathlib import Path

import torch
from torch import nn

from .dataset import create_dataloaders
from .models.race_model import build_race_model
from .utils.config import load_config
from .utils.logger import get_logger


def train_from_config(config_path: str = "configs/config.dev.yaml") -> None:
    cfg = load_config(config_path)
    logger = get_logger("training")

    train_cfg = cfg.get("training", {})
    data_dir_str = train_cfg.get("data_dir", "data/dataset")
    output_dir_str = train_cfg.get("output_dir", "models")
    num_classes = int(train_cfg.get("num_classes", 2))
    batch_size = int(train_cfg.get("batch_size", 16))
    num_epochs = int(train_cfg.get("num_epochs", 5))
    lr = float(train_cfg.get("learning_rate", 1e-4))


    # 解析路径：相对于项目根目录（face_race_service）
    # __file__ = face_race_service/training_service/app/train_race_model.py
    # parents[0] = face_race_service/training_service/app/
    # parents[1] = face_race_service/training_service/
    # parents[2] = face_race_service/
    project_root = Path(__file__).resolve().parents[2]
    data_dir = project_root / data_dir_str if not Path(data_dir_str).is_absolute() else Path(data_dir_str)
    output_dir = project_root / output_dir_str if not Path(output_dir_str).is_absolute() else Path(output_dir_str)

    # 检查数据目录是否存在
    if not data_dir.exists():
        logger.error(f"数据目录不存在: {data_dir}")
        logger.error(f"请创建以下目录结构并放入训练数据:")
        logger.error(f"  {data_dir}/")
        logger.error(f"    black/      # 黑人人脸图片")
        logger.error(f"    non_black/  # 其他人种人脸图片")
        raise FileNotFoundError(f"数据目录不存在: {data_dir}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    logger.info(f"Using device: {device}")
    logger.info(f"数据目录: {data_dir}")
    logger.info(f"输出目录: {output_dir}")

    train_loader, val_loader, class_names = create_dataloaders(
        data_dir=str(data_dir),
        batch_size=batch_size,
    )
    logger.info("Class names: %s", class_names)

    model = build_race_model(num_classes=num_classes).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    for epoch in range(num_epochs):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0

        for images, labels in train_loader:
            images = images.to(device)
            labels = labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * images.size(0)
            _, preds = torch.max(outputs, 1)
            correct += (preds == labels).sum().item()
            total += labels.size(0)

        train_loss = running_loss / total if total > 0 else 0.0
        train_acc = correct / total if total > 0 else 0.0

        # 简单验证
        model.eval()
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for images, labels in val_loader:
                images = images.to(device)
                labels = labels.to(device)
                outputs = model(images)
                _, preds = torch.max(outputs, 1)
                val_correct += (preds == labels).sum().item()
                val_total += labels.size(0)

        val_acc = val_correct / val_total if val_total > 0 else 0.0
        logger.info(
            "Epoch [%d/%d] Train Loss: %.4f Train Acc: %.4f Val Acc: %.4f",
            epoch + 1,
            num_epochs,
            train_loss,
            train_acc,
            val_acc,
        )

    # 保存模型
    output_dir.mkdir(parents=True, exist_ok=True)
    save_path = output_dir / "race_model.pth"
    torch.save(
        {
            "model_state": model.state_dict(),
            "class_names": class_names,
        },
        save_path,
    )
    logger.info("训练完成，模型已保存到: %s", save_path)


if __name__ == "__main__":
    # 方便直接在 PyCharm 中运行
    train_from_config()




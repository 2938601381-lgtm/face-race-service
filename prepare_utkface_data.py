"""
从 UTKFace 数据集准备训练数据
UTKFace 文件名格式: [age]_[gender]_[race]_[date&time].jpg
其中 race: 0=White, 1=Black, 2=Asian, 3=Indian, 4=Others
"""
import os
import shutil
from pathlib import Path
from tqdm import tqdm


def prepare_utkface_data(utkface_dir: str, output_dir: str):
    """
    从 UTKFace 数据集提取并分类数据
    
    Args:
        utkface_dir: UTKFace 数据集所在目录（包含所有图片）
        output_dir: 输出目录（将在其中创建 black/ 和 non_black/ 文件夹）
    """
    utkface_path = Path(utkface_dir)
    output_path = Path(output_dir)
    
    black_dir = output_path / "black"
    non_black_dir = output_path / "non_black"
    black_dir.mkdir(parents=True, exist_ok=True)
    non_black_dir.mkdir(parents=True, exist_ok=True)
    
    # 统计
    black_count = 0
    non_black_count = 0
    skipped = 0
    
    # 支持的图片格式
    img_extensions = {'.jpg', '.jpeg', '.png', '.bmp'}
    
    print(f"开始处理 UTKFace 数据集: {utkface_dir}")
    print("文件名格式: [age]_[gender]_[race]_[date&time].jpg")
    print("race: 0=White, 1=Black, 2=Asian, 3=Indian, 4=Others")
    
    image_files = [f for f in utkface_path.iterdir() 
                   if f.is_file() and f.suffix.lower() in img_extensions]
    
    for img_file in tqdm(image_files, desc="处理图片"):
        try:
            # 解析文件名: [age]_[gender]_[race]_[date&time].jpg
            parts = img_file.stem.split('_')
            if len(parts) < 3:
                skipped += 1
                continue
            
            race = int(parts[2])
            
            # race == 1 表示 Black，其他归类为 non_black
            if race == 1:
                target_dir = black_dir
                black_count += 1
            else:
                target_dir = non_black_dir
                non_black_count += 1
            
            # 复制文件（保留原始文件名）
            shutil.copy2(img_file, target_dir / img_file.name)
            
        except (ValueError, IndexError) as e:
            skipped += 1
            continue
    
    print("\n处理完成!")
    print(f"Black (黑人): {black_count} 张")
    print(f"Non-Black (其他人种): {non_black_count} 张")
    print(f"跳过 (无法解析): {skipped} 张")
    print(f"\n数据已保存到: {output_dir}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("使用方法:")
        print("  python prepare_utkface_data.py <UTKFace目录> <输出目录>")
        print("\n示例:")
        print("  python prepare_utkface_data.py ./utkface_raw ./data/dataset")
        sys.exit(1)
    
    utkface_dir = sys.argv[1]
    output_dir = sys.argv[2]
    
    prepare_utkface_data(utkface_dir, output_dir)


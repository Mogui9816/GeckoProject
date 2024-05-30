import os
from torch.utils.data import Dataset, DataLoader, random_split
from PIL import Image
import torchvision.transforms as transforms

transform = transforms.Compose([
    transforms.Resize((300,300)),  # 將圖片調整為指定大小
    transforms.RandomHorizontalFlip(),  # 隨機水平翻轉
    transforms.RandomRotation(15),  # 隨機旋轉
    transforms.ToTensor(),  # 將圖片轉換為Tensor
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])  # 歸一化
])

class HierarchicalImageFolder(Dataset):
    def __init__(self, root_dir, transform=None):
        self.root_dir = root_dir
        self.transform = transform
        self.samples = []
        self.class_to_idx = {}
        self.idx_to_class = {}  # 新增的字典

        for major_class in os.listdir(root_dir):
            for minor_class in os.listdir(os.path.join(root_dir, major_class)):
                if minor_class not in self.class_to_idx:
                    idx = len(self.class_to_idx)
                    self.class_to_idx[minor_class] = idx
                    self.idx_to_class[idx] = minor_class  # 新增的映射
                for image_file in os.listdir(os.path.join(root_dir, major_class, minor_class)):
                    self.samples.append((os.path.join(root_dir, major_class, minor_class, image_file), self.class_to_idx[minor_class]))

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        image_path, minor_class = self.samples[idx]
        image = Image.open(image_path).convert('RGB')
        if self.transform:
            image = self.transform(image)

        return image, minor_class
    
def main():
    # 創建數據集對象
    dataset = HierarchicalImageFolder(root_dir='/home/mogui/Desktop/geckoweb/geckos', transform=transform)
    class_to_idx = dataset.class_to_idx
    idx_to_class = dataset.idx_to_class

    print(idx_to_class,class_to_idx)
if __name__ == '__main__':
    main()
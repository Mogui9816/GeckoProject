import os
import torch
import torchvision.transforms as transforms
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader, random_split
from PIL import Image
from tqdm import tqdm
import torchvision.models as models
from torchvision.models.resnet import ResNet152_Weights

# 定義數據轉換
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


class ResNetModel(nn.Module):
    def __init__(self, num_classes):
        super(ResNetModel, self).__init__()
        self.resnet152 = models.resnet152(weights=ResNet152_Weights.IMAGENET1K_V1)
        num_features = self.resnet152.fc.in_features
        self.resnet152.fc = nn.Sequential(
            nn.Dropout(0.5),
            nn.Linear(num_features, num_classes)
        )

    def forward(self, x):
        x = self.resnet152(x)
        return x


def train_model(model, criterion, optimizer, train_loader, device,num_epochs=100):
    for epoch in range(num_epochs):  # 對數據集進行多次迭代
        running_loss = 0.0
        correct = 0
        total = 0
        for i, data in tqdm(enumerate(train_loader, 0)):  # 遍歷數據加載器中的所有數據
            inputs, labels = data  # 從數據中獲取輸入和標籤
            inputs, labels = inputs.to(device), labels.to(device)  # 將輸入和標籤移到設備上
            optimizer.zero_grad()  # 將優化器的梯度緩衝區清零
            outputs = model(inputs)  # 將輸入數據通過模型進行前向傳播
            _, predicted = torch.max(outputs.data, 1)  # 獲取預測結果
            total += labels.size(0)  # 更新總樣本數
            correct += (predicted == labels).sum().item()  # 更新正確預測的樣本數
            loss = criterion(outputs, labels)  # 計算損失
            loss.backward()  # 進行反向傳播
            optimizer.step()  # 更新權重
            running_loss += loss.item()  # 累計損失
            if i % 2000 == 1999:  # 每2000個批次打印一次平均損失
                print('[%d, %5d] loss: %.3f' % (epoch + 1, i + 1, running_loss / 2000))
                running_loss = 0.0
        print('Accuracy of the network on the train images: %d %%' % (100 * correct / total))  # 打印訓練準確率
    print('Finished Training')

def evaluate_model(model, test_loader,device):
    correct = 0
    total = 0
    with torch.no_grad():  # 測試階段不需要計算梯度
        for data in test_loader:  # 遍歷測試數據加載器中的所有數據
            images, labels = data  # 從數據中獲取圖像和標籤
            images, labels = images.to(device), labels.to(device)  # 將圖像和標籤移到設備上
            outputs = model(images)  # 將圖像通過模型進行前向傳播
            _, predicted = torch.max(outputs.data, 1)  # 獲取預測結果
            total += labels.size(0)  # 更新總樣本數
            correct += (predicted == labels).sum().item()  # 更新正確預測的樣本數
    print('Accuracy of the network on the test images: %d %%' % (100 * correct / total))  # 打印準確率
    
def main():
    # 創建數據集對象
    dataset = HierarchicalImageFolder(root_dir='/home/mogui/Desktop/geckoweb/geckos', transform=transform)
    # 計算訓練、驗證和測試集的大小
    train_size = int(0.7 * len(dataset))
    val_size = int(0.15 * len(dataset))
    test_size = len(dataset) - train_size - val_size
    # 將數據集分割為訓練、驗證和測試集
    train_dataset, val_dataset, test_dataset = random_split(dataset, [train_size, val_size, test_size])
    # 創建數據加載器
    train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=16)
    test_loader = DataLoader(test_dataset, batch_size=16)
    # 獲取類別數量
    num_classes = len(dataset.class_to_idx)
    # 創建模型對象
    model = ResNetModel(num_classes)
    # 檢查是否有可用的GPU
    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    model = model.to(device)
    # 定義損失函數
    criterion = nn.CrossEntropyLoss()
    # 定義優化器
    optimizer = optim.SGD(model.parameters(), lr=0.001, momentum=0.9, weight_decay=0.0005)
    # 訓練模型
    train_model(model, criterion, optimizer, train_loader, device)
    # 評估模型
    evaluate_model(model, test_loader, device)
    torch.save(model.state_dict(), 'model.pth')  # 保存模型參數

if __name__ == "__main__":
    main()  # 運行主函數 
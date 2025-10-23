# UltraSAM Light

UltraSAM Light 是一个基于 PyTorch 的轻量级图像分割工具，适用于快速推理和部署。该项目基于 [Gitee](https://gitee.com) 平台托管，旨在提供高效、易用的图像分割解决方案。

## 特性

- **轻量高效**：优化模型结构，适用于资源受限的设备。
- **快速推理**：支持单张图像的快速分割。
- **模块化设计**：代码结构清晰，便于扩展和二次开发。

## 文件结构

```
ultra-sam-light/
├── inference_ultrasam.py       # 推理入口
├── models/
│   ├── __init__.py
│   └── ultrasam.py             # UltraSAM 模型定义
├── sam_weights/
│   └── UltraSam.pth            # 预训练模型权重
├── utils/
│   ├── helper.py
│   ├── preprocess.py           # 图像预处理
│   └── visualization.py        # 分割结果可视化
```

## 使用方法

### 1. 安装依赖

确保已安装以下依赖：

- Python 3.8+
- PyTorch
- OpenCV
- NumPy

可通过以下命令安装依赖：

```bash
pip install torch opencv-python numpy
```

### 2. 运行推理

使用 `inference_ultrasam.py` 脚本进行图像分割：

```bash
python inference_ultrasam.py --image_path path/to/your/image.jpg
```

该脚本将输出分割结果，并使用 `visualization.py` 显示或保存分割掩码。

## 模型加载

默认情况下，`UltraSAM` 类会加载 `sam_weights/UltraSam.pth` 中的预训练权重。可通过指定 `weight_path` 参数加载其他模型权重。

## 工具说明

- `preprocess.py`: 提供图像预处理功能，如缩放、归一化等。
- `visualization.py`: 提供分割结果的可视化功能，如叠加掩码到原图。
- `helper.py`: 提供辅助函数，便于模块间调用。

## 贡献指南

欢迎提交 PR 或 Issue 来改进本项目。请遵循以下步骤：

1. Fork 项目
2. 创建新分支 (`git checkout -b feature/new-feature`)
3. 提交更改 (`git commit -m 'Add new feature'`)
4. 推送分支 (`git push origin feature/new-feature`)
5. 创建 Pull Request

## 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。
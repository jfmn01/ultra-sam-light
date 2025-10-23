
import torch

class UltraSAM:
    def __init__(self, weight_path="sam_weights/UltraSam.pth"):
        self.weight_path = weight_path
        print(f"加载模型权重: {self.weight_path}")
        self.model = None

    def infer(self, image_path):
        print(f"对图像 {image_path} 进行分割推理")
        return f"output/{os.path.basename(image_path)}_mask.png"

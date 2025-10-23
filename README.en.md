# UltraSAM Light

UltraSAM Light is a lightweight image segmentation tool based on PyTorch, designed for fast inference and deployment. This project is hosted on the [Gitee](https://gitee.com) platform, aiming to provide efficient and user-friendly image segmentation solutions.

## Features

- **Lightweight and Efficient**: Optimized model architecture suitable for resource-constrained devices.
- **Fast Inference**: Supports fast segmentation of single images.
- **Modular Design**: Clear code structure that facilitates extension and secondary development.

## File Structure

```
ultra-sam-light/
├── inference_ultrasam.py       # Inference entry point
├── models/
│   ├── __init__.py
│   └── ultrasam.py             # UltraSAM model definition
├── sam_weights/
│   └── UltraSam.pth            # Pretrained model weights
├── utils/
│   ├── helper.py
│   ├── preprocess.py           # Image preprocessing
│   └── visualization.py        # Segmentation result visualization
```

## Usage

### 1. Install Dependencies

Ensure the following dependencies are installed:

- Python 3.8+
- PyTorch
- OpenCV
- NumPy

You can install the dependencies using the following command:

```bash
pip install torch opencv-python numpy
```

### 2. Run Inference

Use the `inference_ultrasam.py` script to perform image segmentation:

```bash
python inference_ultrasam.py --image_path path/to/your/image.jpg
```

This script will output the segmentation results and use `visualization.py` to display or save the segmentation mask.

## Model Loading

By default, the `UltraSAM` class loads the pretrained weights from `sam_weights/UltraSam.pth`. Other model weights can be loaded by specifying the `weight_path` parameter.

## Tool Description

- `preprocess.py`: Provides image preprocessing functions such as scaling and normalization.
- `visualization.py`: Provides visualization capabilities for segmentation results, such as overlaying masks onto the original image.
- `helper.py`: Provides auxiliary functions for easier inter-module calling.

## Contribution Guide

Pull requests or issues to improve this project are welcome. Please follow these steps:

1. Fork the project
2. Create a new branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -m 'Add new feature'`)
4. Push the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
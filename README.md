# Image Downscaling and Super-Resolution

An image processing project that explores image downscaling and reconstruction using traditional interpolation techniques and deep-learning-based super-resolution.

## 📌 Project Overview

Image downscaling reduces the resolution of an image, resulting in the loss of visual information. Super-resolution techniques attempt to reconstruct a high-resolution image from its low-resolution version.

This project compares five reconstruction techniques:

- Nearest Neighbor Interpolation
- Bilinear Interpolation
- Bicubic Interpolation (Custom Implementation)
- Lanczos Interpolation
- ESPCN (Efficient Sub-Pixel Convolutional Neural Network)

The reconstructed images are evaluated against the original image using PSNR and SSIM metrics.

## 🚀 Google Colab

Run the complete project in Google Colab:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]([YOUR_COLAB_NOTEBOOK_LINK](https://colab.research.google.com/drive/1cBXGWV6AIAU_Qc7nFScIenNggSqP0N0G?usp=sharing))

**Colab Notebook:** [Click here to open the notebook](YOUR_COLAB_NOTEBOOK_LINK)

## 🛠️ Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib
- scikit-image
- Google Colab
- ESPCN Pretrained Model

## ⚙️ Methodology

### 1. Image Downscaling

A high-resolution image is selected and downscaled using OpenCV.

The scaling factor is calculated using:

```python
s = 2 + (k % 3)
```

### 2. Image Reconstruction

The low-resolution image is reconstructed using five different methods.

| Method | Description |
|---|---|
| Nearest Neighbor | Copies the nearest pixel value. |
| Bilinear | Uses a weighted average of four neighboring pixels. |
| Bicubic | Uses a 4 × 4 pixel neighborhood and a custom Keys cubic kernel (a = -0.5). |
| Lanczos | Uses a windowed sinc function for image reconstruction. |
| ESPCN | Uses a pretrained deep-learning model for super-resolution. |

### 3. Performance Evaluation

The reconstructed images are compared with the original image using:

- **PSNR (Peak Signal-to-Noise Ratio):** Measures pixel-level reconstruction accuracy.
- **SSIM (Structural Similarity Index):** Measures structural similarity between images.

Edge-only PSNR and SSIM are also calculated using a Canny edge mask to evaluate reconstruction quality around image boundaries.

## 📊 Results

The following table shows the experimental results.

| Method | Full PSNR (dB) | Full SSIM | Edge PSNR (dB) | Edge SSIM |
|---|---:|---:|---:|---:|
| Nearest Neighbor | 17.8568 | **0.3660** | 17.5444 | **0.3425** |
| Bilinear | 17.8660 | 0.3244 | 17.5529 | 0.2968 |
| Bicubic | **17.9672** | 0.3561 | **17.6531** | 0.3285 |
| Lanczos | 17.9426 | 0.3620 | 17.6287 | 0.3347 |
| ESPCN | 17.8537 | 0.3235 | 17.5403 | 0.2949 |

### 🏆 Best Results

- **Best Full Image PSNR:** Bicubic – 17.9672 dB
- **Best Full Image SSIM:** Nearest Neighbor – 0.3660
- **Best Edge PSNR:** Bicubic – 17.6531 dB
- **Best Edge SSIM:** Nearest Neighbor – 0.3425

## 🖼️ Visual Results

Add your generated images to an `images` folder in the repository.

### Original and Reconstructed Images

![Image Reconstruction Results](images/reconstruction_results.png)

### Error Maps

![Error Maps](images/error_maps.png)

> Replace the image filenames above with the actual filenames you upload to your repository.

## 📈 Discussion

The experimental results show that Bicubic interpolation achieved the highest PSNR, while Nearest Neighbor achieved the highest SSIM.

Lanczos produced results close to Bicubic but did not achieve the best numerical scores. ESPCN also did not outperform the traditional interpolation methods in this experiment.

The relatively small differences in PSNR are consistent with the visually similar error maps.

One possible reason for ESPCN's performance is a mismatch between the downscaling method used in this experiment and the degradation method used during model training. Deep-learning-based methods can also generate plausible details that differ from the actual original image, affecting numerical evaluation metrics.

These results demonstrate that more advanced algorithms do not necessarily guarantee better reconstruction accuracy for every image.

## 📁 Repository Structure

```text
Image-Downscaling-Super-Resolution/
│
├── README.md
│
├── images/
│   ├── reconstruction_results.png
│   └── error_maps.png
│
└── notebook/
    └── image_super_resolution.ipynb
```

## 🎯 Conclusion

This project demonstrates image downscaling and reconstruction using traditional interpolation techniques and a deep-learning-based super-resolution model.

Bicubic interpolation achieved the highest PSNR, whereas Nearest Neighbor achieved the highest SSIM in the experiment. The results highlight how reconstruction performance depends on image characteristics, scaling factors, and the algorithms used.

## 👨‍💻 Author

**[Your Name]**

[GitHub Profile](YOUR_GITHUB_PROFILE_LINK)

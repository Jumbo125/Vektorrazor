# Third-party notices: Real-ESRGAN / ncnn Vulkan

Vektorrazor can optionally use bundled Real-ESRGAN ncnn Vulkan binaries and model files for offline AI upscaling.

Real-ESRGAN, Real-ESRGAN ncnn Vulkan, ncnn and related model files are third-party components.
They are not developed by the Vektorrazor project.

## Included / referenced third-party components

### Real-ESRGAN

Project:
Real-ESRGAN

Upstream:
https://github.com/xinntao/Real-ESRGAN

Purpose:
Practical image and video restoration / super-resolution.

Authors / paper attribution:
Xintao Wang, Liangbin Xie, Chao Dong, Ying Shan
Tencent ARC Lab; Shenzhen Institutes of Advanced Technology, Chinese Academy of Sciences

License:
BSD 3-Clause License

Copyright notice:
Copyright (c) 2021, Xintao Wang

### Real-ESRGAN ncnn Vulkan

Project:
Real-ESRGAN ncnn Vulkan

Upstream:
https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan

Purpose:
Portable ncnn/Vulkan implementation of Real-ESRGAN for Windows, Linux and macOS.

License:
MIT License

Note:
The upstream project states that it is the ncnn implementation of Real-ESRGAN and that it heavily borrows from realsr-ncnn-vulkan.

### ncnn

Project:
ncnn

Upstream:
https://github.com/Tencent/ncnn

Purpose:
High-performance neural-network inference framework used by the portable ncnn Vulkan implementation.

License:
BSD 3-Clause License, with additional third-party component notices in the upstream ncnn license file.

Copyright notice:
Copyright (C) 2017 Tencent. All rights reserved.

### realsr-ncnn-vulkan

Project:
realsr-ncnn-vulkan

Upstream:
https://github.com/nihui/realsr-ncnn-vulkan

Purpose:
ncnn/Vulkan super-resolution implementation that is acknowledged by Real-ESRGAN ncnn Vulkan as a source it heavily borrows from.

License:
MIT License

## Model files

The bundled model files in this directory, for example files ending in `.param` and `.bin`, are third-party AI model files used by Real-ESRGAN ncnn Vulkan.

They are included only to make offline upscaling possible inside Vektorrazor.
They are not trained or authored by the Vektorrazor project.

## No endorsement

The names Real-ESRGAN, ncnn, Tencent, Xintao Wang and other third-party names are used only for attribution and license compliance.

Their inclusion does not imply endorsement of Vektorrazor by the original authors, contributors or organizations.

## Required license files

For release packages, keep this notice together with the corresponding original license files where available, for example:

- LICENSE_REAL_ESRGAN_BSD3.txt
- LICENSE_REAL_ESRGAN_NCNN_VULKAN_MIT.txt
- LICENSE_NCNN.txt
- LICENSE_REALSR_NCNN_VULKAN_MIT.txt

If the bundled binaries or models are updated, this notice and the included license files should be checked again against the upstream packages.

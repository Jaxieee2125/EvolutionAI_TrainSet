import torch
import torch_directml

# Kiểm tra xem DirectML có khả dụng không
if torch_directml.is_available():
    dml = torch_directml.device()
    print(f"DirectML device is available: {dml}")
    # Tạo một tensor trên thiết bị DirectML
    tensor = torch.tensor([1.0, 2.0]).to(dml)
    print("Tensor created on DirectML device:")
    print(tensor)
else:
    print("DirectML is not available.")
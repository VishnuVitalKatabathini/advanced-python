import torch
print(torch.cuda.is_available())  # Should print True
print(torch.cuda.get_device_name(0))  # Should show GTX 1650
print(torch.__version__)

#tensorflow installation checking
import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))


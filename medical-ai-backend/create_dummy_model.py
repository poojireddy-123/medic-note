# create_dummy_model.py
import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np

# small model: input 224x224x3, two classes
inputs = tf.keras.Input(shape=(224,224,3))
x = layers.Conv2D(16, 3, activation='relu')(inputs)
x = layers.MaxPooling2D()(x)
x = layers.Conv2D(32, 3, activation='relu')(x)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dense(64, activation='relu')(x)
outputs = layers.Dense(2, activation='softmax')(x)
model = models.Model(inputs, outputs)
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# save model
model.save('model/model.h5')
print("Dummy model saved to model/model.h5")

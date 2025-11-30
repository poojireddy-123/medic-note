import numpy as np
import tensorflow as tf
import cv2

def generate_gradcam(model, img_array, layer_name=None):
    # If layer name is not specified, automatically pick last conv layer
    if layer_name is None:
        for layer in reversed(model.layers):
            if len(layer.output_shape) == 4:  # convolution output shape
                layer_name = layer.name
                break
    
    grad_model = tf.keras.models.Model(
        [model.inputs], 
        [model.get_layer(layer_name).output, model.output]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = tf.reduce_max(predictions)

    grads = tape.gradient(loss, conv_outputs)

    guided_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    conv_outputs = conv_outputs[0]
    heatmap = np.dot(conv_outputs, guided_grads)

    heatmap = np.maximum(heatmap, 0)
    heatmap /= np.max(heatmap)

    heatmap = cv2.resize(heatmap, (128, 128))
    heatmap = np.uint8(255 * heatmap)

    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

    return heatmap

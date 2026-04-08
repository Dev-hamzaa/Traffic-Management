# Model Weight Notes

This project uses the model weight file:

- `models/TrafficControlBestModel.pt`

## What "weights" means

The `.pt` file stores the learned parameters of the trained model.
These learned numeric parameters are called weights.
They are what the model uses at inference time to recognize objects in images or video without retraining.

## Verified details for this model

The following details were checked directly from the weight file in this repository:

- Task type: `detect`
- Model class: `DetectionModel`
- Parameter count: about `3,011,043`
- File size: about `6.0 MB`
- Classes stored in the model: `{0: 'Vehicle'}`

## Important conclusion

This weight file is a single-class vehicle detector.
It is trained to detect `Vehicle` as one category.

That means this model does not natively separate vehicles into labels like:

- `Car`
- `Bike`
- `Bus`
- `Truck`

If the application shows labels such as `car` or `bike`, those labels are not coming from this exact weight file.
They would have to come from:

- a different multi-class trained model, or
- extra logic added outside this model.

## Architecture summary

The loaded model metadata shows:

- `depth_multiple: 0.33`
- `width_multiple: 0.25`
- `nc: 1`

This is consistent with a small YOLOv8-style detection model, which is suitable for faster inference.

## Where this model is used

The current live stream code loads this file from:

- `prototype_stream.py`

Specifically, the model path is set there for the single-camera live detection page.

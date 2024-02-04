<p align="center">
  <img src="docs/media/banner.svg" alt="iRL: mixed reality for the masses" width="100%">
</p>

<p align="center">
  <a href="https://hackncstate2024.devpost.com/"><img alt="Hack_NCState 2024" src="https://img.shields.io/badge/Hack__NCState_2024-CC0000?style=for-the-badge"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white">
  <img alt="YOLOv5" src="https://img.shields.io/badge/YOLOv5-111F68?style=for-the-badge">
  <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white">
  <img alt="Kinect V2" src="https://img.shields.io/badge/Kinect_V2-107C10?style=for-the-badge">
</p>

<p align="center">
  <a href="#demo">Demo</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#run-it">Run it</a> ·
  <a href="https://devpost.com/software/night-loops">Devpost</a>
</p>

iRL turns an ordinary phone-style VR headset into a night-vision mixed reality view. A Kinect V2 supplies
infrared, colour and depth, and YOLOv5 labels people and obstacles in the feed.

## Demo

<!-- VIDEO: replace the link and thumbnail below to change the demo -->
<p align="center">
  <a href="https://youtu.be/_MjwU_iyw4w"><img src="docs/media/video.jpg" alt="Watch the demo on YouTube" width="720"></a>
  <br><sub><a href="https://youtu.be/_MjwU_iyw4w">▶ Watch the demo on YouTube</a></sub>
</p>

## Seeing in the dark

<img src="docs/media/detection-ir.jpg" alt="YOLOv5 detecting a person and a laptop on the infrared feed, next to the same scene without infrared" width="100%">



<table>
<tr>
<td width="33%" valign="top"><img src="docs/media/sensor-modes.jpg" alt="Infrared, depth, colour and combined views" width="100%"><br><sub>Infrared, depth, colour and combined views</sub></td>
<td width="33%" valign="top"><img src="docs/media/headset.jpg" alt="VR headset" width="100%"><br><sub>VR headset</sub></td>
<td width="33%" valign="top"><img src="docs/media/kinect.jpg" alt="Kinect V2" width="100%"><br><sub>Kinect V2</sub></td>
</tr>
</table>

## How it works

```mermaid
flowchart LR
    K[Kinect V2] -- libfreenect2 --> O[OBS split-screen view]
    O -- video stream --> D[YOLOv5 detection]
    O --> H[VR headset]
```

The Kinect capture ([libfreenect2](https://github.com/OpenKinect/libfreenect2)) and the split-screen layout
([OBS](https://obsproject.com/)) were set up outside this repository. The code here is the detection side.

## Project layout

| Path | What is in it |
|---|---|
| `detect.py` | YOLOv5 detection script, adapted to read a live camera or stream |
| `STREEMEY.py` | Earlier experiment that reads an RTMP stream and runs YOLOv5 from PyTorch Hub |
| `yolov5s.pt` | Pretrained YOLOv5 small weights |

## Run it

`detect.py` runs from inside a copy of YOLOv5:

```bash
git clone https://github.com/ultralytics/yolov5
cp detect.py yolov5s.pt yolov5/
cd yolov5
pip install -r requirements.txt
python detect.py --weights yolov5s.pt --source 2
```

The script reads no command-line options, so to change the camera edit `source` in `run()` (the default is `0`).

## Known limitations

- `STREEMEY.py` passes a tensor to the Hub model and then expects six values per detection, which the raw output does not provide. Use `detect.py`.

## Credits

`detect.py` and `yolov5s.pt` come from [Ultralytics YOLOv5](https://github.com/ultralytics/yolov5), licensed under AGPL-3.0.

# Youtube music download script
![](icon.png)

# Description
This Python script allows you to download audio from YouTube videos. 
It can save the entire video as a single audio file, and if the video 
contains chapters, it will also automatically split the audio into 
separate files for each chapter.

# Table of Contents

- [Youtube music download script](#youtube-music-download-script)
- [Description](#description)
- [Table of Contents](#table-of-contents)
- [Features:](#features)
- [Requirements:](#requirements)
- [Installation](#installation)
  - [1. Clone the Repository](#1-clone-the-repository)
  - [2. Create virtual enviroment for python](#2-create-virtual-enviroment-for-python)
  - [3. Install dependencies](#3-install-dependencies)
- [Usage](#usage)
  - [1. Activate virtual enviroment(if not activated)](#1-activate-virtual-enviromentif-not-activated)
  - [2. Run script](#2-run-script)
- [Contributing](#contributing)
- [License](#license)

# Features:
- Download the full audio of any YouTube video in MP3 format.
- Automatically detect and split chapters if available.
- Safe filenames for chapter audio files.
- Organizes downloads in timestamped folders.
- Supports multiple YouTube links as command-line arguments.

# Requirements:
- Python 3
- ffmpeg (must be installed and available in PATH)

# Installation

## 1. Clone the Repository
```bash
git clone https://github.com/Vasya-556/Youtube-music-download-script.git
cd Youtube music download Youtube-music-download-script
```

## 2. Create virtual enviroment for python
```bash
python -m venv env
# On Windows
env\Scripts\activate
# On macOS/Linux
source env/bin/activate
```

## 3. Install dependencies
```bash
pip install -r requirements.txt
```

# Usage

## 1. Activate virtual enviroment(if not activated)
```bash
# On Windows
env\Scripts\activate
# On macOS/Linux
source env/bin/activate
```

## 2. Run script
```bash
python main.py "link1" "link2" ...
``` 

# Contributing

Pull requests are welcome.

# License

[MIT](LICENSE)
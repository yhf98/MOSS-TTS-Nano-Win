moss-tts-nano generate --prompt-speech assets/audio/zh_1.wav --text "欢迎关注模思智能、上海创智学院与复旦大学自然语言处理实验室。"--disable_tn


python run_moss_tts.py --model-path D:\moss_model --prompt-speech assets/audio/fixed.wav --text "欢迎关注模思智能、上海创智学院与复旦大学自然语言处理实验室。"


python run_moss_tts.py   --model-path D:\moss_model   --prompt-speech assets/audio/fixed.wav  --text "欢迎关注模思智能、上海创智学院与复旦大学自然语言处理实验室。"


python infer.py --checkpoint D:\moss_model --prompt-audio-path assets/audio/fixed.wav --text "测试一下"


pyinstaller ^
  --onefile ^
  --name moss_tts ^
  --hidden-import torch ^
  --hidden-import torchaudio ^
  --hidden-import transformers ^
  --hidden-import transformers.dynamic_module_utils ^
  --hidden-import transformers.models.auto ^
  run_moss_tts.py


moss_tts.exe ^
  --model-path D:/moss_model3 ^
  --prompt-speech D:/workspace/moss-tts-nano/MOSS-TTS-Nano/assets/audio/zh_1.wav ^
  --text "你是谁" ^
  --output D:/workspace/moss-tts-nano/MOSS-TTS-Nano/outputs/test001.wav

moss_tts.exe --text 哈哈哈 --model-path E:/moss_model --prompt-speech D:/workspace/moss-tts-nano/MOSS-TTS-Nano/assets/audio/zh_1.wav --output E:\projects\moss-tts\test.wav

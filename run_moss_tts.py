import argparse
import os
from pathlib import Path

from huggingface_hub import snapshot_download


def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--model-path", required=True, help="模型目录，比如 D:\\moss_model")
    parser.add_argument("--prompt-speech", required=True, help="参考音频（用于声音克隆）")
    parser.add_argument("--text", required=True, help="要生成的文本")
    parser.add_argument("--output", default="outputs/output.wav", help="输出音频路径")

    parser.add_argument("--device", default="auto")
    parser.add_argument("--dtype", default="auto")

    return parser.parse_args()


def ensure_model(model_path: str):
    model_path = Path(model_path)

    if (model_path / "config.json").exists():
        print(f"[OK] Model already exists at {model_path}")
        return

    print(f"[INFO] Downloading model to {model_path} ...")

    # ✅ 用 Python API 替代 subprocess
    snapshot_download(
        repo_id="OpenMOSS-Team/MOSS-TTS-Nano",
        local_dir=str(model_path),
        local_dir_use_symlinks=False,  # Windows 必须关
        resume_download=True
    )

    print(f"[OK] Model downloaded to {model_path}")


def run_infer(args):
    import infer

    argv = [
        "--checkpoint", args.model_path,
        "--prompt-audio-path", args.prompt_speech,
        "--text", args.text,
        "--output-audio-path", args.output,
        "--mode", "voice_clone",
        "--device", args.device,
        "--dtype", args.dtype,
    ]

    print("[RUN] infer.main(", argv, ")")

    infer.main(argv)


def main():
    args = parse_args()

    # 创建输出目录
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)

    ensure_model(args.model_path)
    run_infer(args)


if __name__ == "__main__":
    main()
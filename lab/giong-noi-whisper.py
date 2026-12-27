"""Cho Whisper large-v3-turbo nghe đoạn không có lời. Chạy sau lab/giong-noi.py:
~/ai-local/music-analysis/bin/python lab/giong-noi-whisper.py"""
import glob, json, os
os.environ["HF_HUB_OFFLINE"] = "1"
import mlx_whisper
M = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--mlx-community--whisper-large-v3-turbo/snapshots/*"))[0]
T = "../../tmp/ail/e/"
R = {"model": "whisper-large-v3-turbo (mlx)", "chay": []}
for ten in ["im", "cau", "cau-im"] + [f"xi-{i}" for i in range(10)] + [f"u-{i}" for i in range(10)] + ["dung-lai-0", "dung-lai-200"]:
    for nn in ("vi", None):
        for loc in (True, False):
            # loc=False: tắt ba ngưỡng tự lọc của Whisper
            k = {} if loc else dict(no_speech_threshold=None, logprob_threshold=None, compression_ratio_threshold=None)
            r = mlx_whisper.transcribe(T + ten + ".wav", path_or_hf_repo=M, language=nn, temperature=0.0, **k)
            s = r["segments"]
            R["chay"].append({"file": ten, "ngon_ngu": nn, "nhan": r.get("language"), "loc": loc, "chu": r["text"].strip()[:200], "p_im": round(s[0]["no_speech_prob"], 3) if s else None})
            print(R["chay"][-1])
json.dump(R, open("lab/giong-noi-whisper.json", "w"), ensure_ascii=False, indent=1)

"""쇼츠 패키지(JSON) -> CapCut 초안 자동 생성.

사용법:
    1) 서버 실행:   python capcut_server.py
    2) 초안 생성:   python make_shorts_draft.py shorts_sample.json

JSON 형식 (shorts_sample.json 참고):
{
  "project_name": "태오_머리핀_도둑",
  "bgm": {"url": "C:/clips/bgm.mp3", "volume": 0.35},          # 선택
  "shots": [
    {"video": "C:/clips/shot1.mp4", "duration": 4, "caption": "자막 문구"},
    ...
  ],
  "hook_text": "첫 2초 큰 훅 문구",                              # 선택
  "draft_folder": "C:/Users/me/AppData/Local/CapCut/User Data/Projects/com.lveditor.draft"  # 선택
}
video는 로컬 경로나 URL. duration을 빼면 클립 길이 전체를 씀.
"""
import json
import sys

import requests

API = "http://127.0.0.1:9001"
W, H = 1080, 1920


def call(route, **payload):
    r = requests.post(f"{API}/{route}", json=payload, timeout=300)
    r.raise_for_status()
    data = r.json()
    if not data.get("success"):
        raise RuntimeError(f"{route} 실패: {data.get('error')}")
    return data.get("output")


def build(spec):
    draft_id = call("create_draft", width=W, height=H)["draft_id"]
    t = 0.0

    for i, shot in enumerate(spec["shots"], 1):
        dur = shot.get("duration")
        if dur is None:
            dur = float(call("get_duration", video_url=shot["video"])["duration"])
        call("add_video", draft_id=draft_id, video_url=shot["video"],
             start=shot.get("clip_start", 0), end=shot.get("clip_start", 0) + dur,
             target_start=t, width=W, height=H, track_name="main",
             volume=shot.get("volume", 0.0))
        if shot.get("caption"):
            call("add_text", draft_id=draft_id, text=shot["caption"],
                 start=t, end=t + dur, track_name="caption",
                 font_size=shot.get("font_size", 10), font_color="#FFFFFF",
                 border_color="#000000", border_width=40.0,
                 transform_y=-0.55, width=W, height=H)
        print(f"  샷 {i}: {t:.1f}s ~ {t + dur:.1f}s  {shot.get('caption', '')}")
        t += dur

    if spec.get("hook_text"):
        call("add_text", draft_id=draft_id, text=spec["hook_text"],
             start=0, end=min(2.5, t), track_name="hook",
             font_size=14, font_color="#FFE600",
             border_color="#000000", border_width=50.0,
             transform_y=0.6, width=W, height=H)

    if spec.get("bgm"):
        bgm = spec["bgm"]
        call("add_audio", draft_id=draft_id, audio_url=bgm["url"],
             start=0, end=t, target_start=0, volume=bgm.get("volume", 0.35),
             track_name="bgm")

    out = call("save_draft", draft_id=draft_id,
               project_name=spec.get("project_name", draft_id),
               draft_folder=spec.get("draft_folder"))
    print(f"완료: 총 {t:.1f}초, draft_id={draft_id}")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("사용법: python make_shorts_draft.py <쇼츠패키지.json>")
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(build(json.load(f)), ensure_ascii=False, indent=2))

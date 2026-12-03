# VectCut 쇼츠 초안 자동 생성

쇼츠 제작 패키지(샷·자막·훅·BGM)를 CapCut 초안으로 바로 만들어주는 도구예요.
[VectCutAPI](https://github.com/sun-guannan/VectCutAPI)가 PC에 설치되어 있어야 해요.

## 준비 (한 번만)

1. VectCutAPI를 설치해요 (`git clone` → `pip install -r requirements.txt`).
2. 이 폴더의 `make_shorts_draft.py`를 VectCutAPI 폴더에 복사해요.

## 쓰는 법

1. VectCutAPI 폴더에서 서버를 켜요: `python capcut_server.py`
2. `shorts_sample.json`을 복사해서 클립 경로·자막·훅 문구를 채워요.
3. 다른 창에서 실행해요: `python make_shorts_draft.py 내쇼츠.json`
4. CapCut을 열면 `project_name` 이름으로 초안이 들어와 있어요.
   안 보이면 JSON의 `draft_folder`에 CapCut 초안 폴더 경로를 적어주세요.

## 만들어지는 것

- 1080×1920 세로 화면, 샷을 순서대로 이어 붙임
- 샷마다 아래쪽 자막 (흰 글씨, 검은 외곽선)
- 처음 2.5초 위쪽 노란 훅 문구
- BGM (볼륨 0.35, 클립 원래 소리는 끔)

자막 크기·위치가 어색하면 `make_shorts_draft.py`의 `font_size`, `transform_y` 값을 조정하세요.

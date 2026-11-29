# 혜화문명동 — 게스트 가이드 (4개 국어)

서울 종로구 동숭4나길 23-4 B02호(**혜화문명동**, 영문 표기 `Hyehwamun Myeongdong`) 게스트용 모바일 웹 가이드입니다.
`projects/neuldam-guide/`(늘담스테이)와 같은 구조·같은 완성도로 만들었습니다.

- **배포 주소**: https://kjs508077-commits.github.io/Hyehwa-guide/
- **QR**: `downloads/hyehwa-guide-qr.png` (같은 URL, `python3 make_qr.py`로 재생성)

## 구성

```
index.html            껍데기(상단바·언어 토글·탭바·라이트박스)
assets/style.css      디자인 (늘담 가이드와 같은 팔레트 계열, 혜화용 색으로 조정)
assets/app.js         화면 렌더 · 언어 전환 · 복사 · 아코디언 · 체크리스트 · 영상 재생
i18n/{ko,en,zh,ja}.json  4개 국어 문구 (구조 동일)
img/*.webp            사진 (모두 WebP)
build.py              검증 + dist 빌드 (+ --preview 로 단일 HTML 미리보기)
deploy.sh             빌드 → main 푸시 → gh-pages 강제 푸시
make_qr.py            배포 URL QR 코드 생성
scripts/verify_live.py 배포본을 모바일 뷰포트(430×932)로 열어 4개 국어 확인 + 스크린샷
scripts/verify_way_video.py  배포본 오시는 길 영상 카드(4개 국어·포스터·임베드) 확인 + 스크린샷
dist/                 배포용 결과물
```

## 빌드

```bash
cd projects/hyehwa-guide
python3 build.py            # 검증 + dist/
python3 build.py --preview  # dist + .preview/hyehwa-guide-preview.html (파일 하나로 열림)
```

`build.py`가 하는 일:

- 4개 국어 JSON의 키 구조가 완전히 같은지 비교 (다르면 실패)
- 현관 비밀번호 `4411*`, 와이파이 `U+Net9D78` / `H8B8643F#9`, 주소 `동숭4나길 23-4`,
  건물 외관 사진, 배출 시간 `19:00` 이 실제로 들어 있는지 확인
- `dist/` 생성 후 CSS·JS에 내용 해시 `?v=`, 이미지마다 `window.__IMGVER__` 해시,
  i18n에 `<meta name="nd-ver">` 해시를 넣어 캐시 갱신
- `.nojekyll`, `robots.txt`(`Disallow: /` — 검색 색인 차단) 생성

## 배포

```bash
sh deploy.sh     # build.py → main 푸시 → gh-pages(강제) 푸시
```

- 저장소: https://github.com/kjs508077-commits/Hyehwa-guide
  - `main` = 소스, `gh-pages` = `dist/` 내용만 루트에 (Pages 소스: `gh-pages` / `/`, legacy build)
- 사이트: https://kjs508077-commits.github.io/Hyehwa-guide/ (1~2분 뒤 반영)
- 2026-11-29에 저장소 이름을 `Hyehws-guide`(생성 시 오타) → **`Hyehwa-guide`** 로 바꾸었습니다(대문자 H가 실제 이름).
  GitHub Pages 경로는 대소문자를 구분해서 `/Hyehwa-guide/`만 열립니다(`/hyehwa-guide/`, `/Hyehws-guide/`는 404).
  주소가 다시 바뀌면 `python3 make_qr.py "새 URL" downloads/hyehwa-guide-qr.png` 로 QR을 다시 만들어야 합니다.
- 인증: 이 작업 환경의 git은 GitHub 연결로 이미 로그인돼 있습니다(저장소 생성·이름 변경 권한은 없음).

## 내용 원칙 (2026-11-29 수정)

| 항목 | 내용 |
| --- | --- |
| 숙소명 | **혜화문명동** (EN `Hyehwamun Myeongdong` / 中 `惠化门明洞` / 日 `恵化門明洞`) |
| 쓰레기 | **기본은 큰방 커튼 뒤 베란다 트롤리에 분리해 모아 두기**(퇴실 후 호스트·청소팀 처리). 외부 배출(월·수·금 19:00~21:00, 계단 위)은 **꼭 필요하거나 원할 때만**, 되도록 하지 않는 편이 좋다는 안내를 4개 국어 첫 카드로 배치 |
| 세탁기·건조기 | 가전 카드 맨 위에 **위치 — 큰방 커튼 뒤 베란다** 안내 + 베란다 실사진. **캡슐세제는 꼭 1개만, 세제 투입구가 아니라 세탁조(드럼) 안에** — 캡슐세제 사진과 함께 4개 국어 강조. 조작부 사진에는 **빨간 번호 1 전원 · 2 표준 코스 · 3 시작/일시정지**를 표시하고 안내 순서도 같은 번호로 맞춤 |
| 수건·생활용품 | 수건은 욕실 안쪽, **헤어드라이어와 핸드 다리미는 화장대 서랍** — 서랍 실사진 포함 |
| 보일러 | 경동나비엔 NR-60DS. **언어별로 표시를 넣은 조절기 사진**(`img/boiler-panel-{ko,en,zh,ja}.webp`) — 사용 가능한 올림(1)·내림(2)은 초록, 예약·외출·빠른온수·전원은 빨간 ✕, 사진 아래에 그 언어 + 한국어 범례 |
| 주소 | 서울특별시 종로구 동숭4나길 23-4, B02호 (03085) |
| 체크인 / 체크아웃 | 16:00 / 12:00 |
| 현관 비밀번호 | 4411* (별표까지) |
| 와이파이 | U+Net9D78 / H8B8643F#9 |
| 세탁기 | LG전자 트롬 드럼세탁기 19kg, F19WDWP |
| 건조기 | LG전자 듀얼 인버터 히트펌프 트롬 건조기 10kg, RH10WTA |
| 도어락 | KOCOM (밖: 터치 후 비밀번호+*, 안: 손잡이 그대로) |
| 오시는 길 영상 | 유튜브 Shorts `PcwylFau_mM` (채널 @hoyajjuns, 1분 20초) — 노션 `How to find us` 페이지(https://www.notion.so/How-to-find-us-248dd2d318778028886fde8a1a4d2eb4) 맨 위 영상. 포스터는 영상 섬네일 중간 프레임을 잘라 `img/video-frame.webp`로 저장, 누르면 임베드 재생 |

## 사진 가공
- 사용자가 보낸 도어락·쓰레기 사진: 상단 사진 부분만 잘라 WebP로 저장
  (`doorlock-out`, `trash-trolley`, `trash-spot`)
- **도어락 안쪽(`doorlock-in`)**: 손잡이가 잘려 있던 사진을 pptx의 같은 사진(손잡이까지 나온 원본)에서 잘라 교체 (2026-11-29)
- 보일러는 같은 기기(NR-60DS)의 깨끗한 사진을 pptx에서 잘라 사용하고, 언어별 표시·범례를 그려
  `boiler-panel-ko/en/zh/ja`로 저장 (원본: `work/hyehwa-v2/boiler-panel-original.webp`)
- 세탁기·건조기 조작부는 pptx 사진(`media/image1.png`, `image13.png`)에 빨간 번호 1·2·3을 그려 사용
  (`washer-panel`, `dryer-panel`)
- 캡슐세제(`detergent-capsule`)·화장대 서랍(`vanity-drawer`)은 혜화 pptx / 청소메뉴얼(혜화) pptx 사진을 잘라 사용
- 걷는 길 사진은 pptx의 빨간 화살표 사진을 그대로 사용 (게스트가 화살표를 따라오도록)

## 검증

```bash
TMPDIR=/workspace/.cache/tmp PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright \
LD_LIBRARY_PATH=/workspace/.cache/chromedeps/usr/lib/x86_64-linux-gnu \
python3 scripts/verify_live.py [배포URL]
```

430×932 모바일 뷰포트로 배포본을 열어 4개 국어의 제목·쓰레기 기본 안내·세탁기 위치를 확인하고,
`downloads/hyehwa-guide-updated-<lang>.png` · `-trash-<lang>.png` · `-laundry-<lang>.png` 를 저장합니다.

오시는 길 영상은 `scripts/verify_way_video.py`로 따로 확인합니다(4개 국어 문구·포스터 로드·YouTube 링크·
재생 버튼을 누른 뒤 `PcwylFau_mM` 임베드로 바뀌는지). 스크린샷은 `downloads/hyehwa-guide-way-video.png`
(한국어) 와 `-en/-zh/-ja.png` 입니다. 헤드리스 브라우저는 YouTube 봇 확인이 뜰 수 있어 실제 재생 화면은
Chrome에서 확인해 `downloads/hyehwa-guide-way-video-playing.png` 로 저장했습니다(1분 20초 Shorts 재생 확인).

# 혜화·명동 Stay — 게스트 가이드 (4개 국어)

서울 종로구 동숭4나길 23-4 B02호(혜화·명동 Stay) 게스트용 모바일 웹 가이드입니다.
`projects/neuldam-guide/`(늘담스테이)와 같은 구조·같은 완성도로 만들었습니다.

## 구성

```
index.html            껍데기(상단바·언어 토글·탭바·라이트박스)
assets/style.css      디자인 (늘담 가이드와 같은 팔레트 계열, 혜화용 색으로 조정)
assets/app.js         화면 렌더 · 언어 전환 · 복사 · 아코디언 · 체크리스트
i18n/{ko,en,zh,ja}.json  4개 국어 문구 (구조 동일)
img/*.webp            사진 (모두 WebP, 1.7MB)
build.py              검증 + dist 빌드 (+ --preview 로 단일 HTML 미리보기)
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
- `.nojekyll`, `robots.txt` 생성 (GitHub Pages 그대로 배포 가능)

## 내용 출처 (2026-11-29 확인)

| 항목 | 값 | 출처 |
| --- | --- | --- |
| 숙소명 | 혜화·명동 Stay | 사용자 요청 / 에어비앤비 리스팅 |
| 주소 | 서울특별시 종로구 동숭4나길 23-4, B02호 (03085) | 에어비앤비 체크인 안내 메시지 |
| 체크인 / 체크아웃 | 16:00 / 12:00 | 에어비앤비 `체크인당일(혜화)` 실제 발송본 |
| 현관 비밀번호 | 4411* (별표까지) | 에어비앤비 2026-11-27 발송본 |
| 와이파이 | U+Net9D78 / H8B8643F#9 | 에어비앤비 발송본 + 드라이브 `숙소안내문구모음(혜화).pptx` |
| 세탁기 | LG전자 트롬 드럼세탁기 19kg, F19WDWP | 사용자 쿠팡 링크 |
| 건조기 | LG전자 듀얼 인버터 히트펌프 트롬 건조기 10kg, RH10WTA | 사용자 쿠팡 링크 |
| 보일러 | 경동나비엔 NR-60DS | 사용자 사진 + pptx |
| 도어락 | KOCOM (밖: 터치 후 비밀번호+*, 안: 손잡이 그대로) | 사용자 사진 |
| 쓰레기 | 큰방 발코니 트롤리 / 월·수·금 19:00~21:00 계단 위 | 사용자 사진 + pptx |
| 건물 외관·걷는 길 | `img/way-01~09`, `img/way-map` | 드라이브 `숙소 찾아오는길.pptx` |
| 공간 사진 | 침실2·다이닝·주방·욕실·세탁실·쉼터 | 드라이브 `혜화` 폴더 사진 |

## 사진 가공

- 사용자가 보낸 도어락·보일러·쓰레기 사진: 상단 사진 부분만 잘라 WebP로 저장
  (`doorlock-out`, `doorlock-in`, `trash-trolley`, `trash-spot`)
- 보일러는 같은 기기(NR-60DS)의 깨끗한 사진을 pptx에서 잘라 사용 (`boiler-panel`)
- 세탁기·건조기 조작부는 pptx 사진에서 잘라 사용 (`washer-panel`, `dryer-panel`)
- 걷는 길 사진은 pptx의 빨간 화살표 사진을 그대로 사용 (게스트가 화살표를 따라오도록)

## 배포 (아직 하지 않음)

브리프에 따라 배포는 사용자가 저장소를 만든 뒤 별도로 진행합니다. GitHub Pages 기준:

```bash
cd projects/hyehwa-guide
python3 build.py
# 새 저장소(예: hyehwa-guide)에 dist/ 내용을 올리면 그대로 동작
```

늘담 가이드처럼 `kjs508077-commits/hyehwa-guide` 저장소 → Settings → Pages →
`main` 브랜치 `/docs` 또는 루트로 지정하면 `https://kjs508077-commits.github.io/hyehwa-guide/` 로 열립니다.

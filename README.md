# 출처 없음

증거물을 만지면 답이 먼저 보인다. 하지만 감정서에는 출처를 댈 수 있는 문장만 남길 수 있다.

과학수사대 순경 김선오가 되어 콜드 케이스 여섯 건을 다시 감정하는 브라우저 게임입니다. 설치 없이 PC와 휴대폰 브라우저에서 할 수 있고, 엔딩은 두 개입니다.

- 소리가 납니다. 방 안의 라디오를 누르면 배경음악과 효과음 크기를 조절할 수 있습니다.
- 진행은 플레이하는 브라우저에 자동으로 저장됩니다.
- 죽음과 사이비 종교를 다루며 직접적인 묘사는 없습니다. 등장하는 인물, 단체, 사건은 모두 허구이며 실제 단체와 관계가 없습니다.

## 실행

GitHub Pages나 다른 웹 서버에서 `index.html`을 엽니다. 배경음악은 `audio/` 폴더에서 불러오므로 함께 있어야 합니다. 파일을 더블클릭해서 열면 게임은 되지만 배경음악은 나오지 않습니다. 내 컴퓨터에서 음악까지 확인하려면 이 폴더에서 `python3 -m http.server`를 실행하고 `http://localhost:8000`을 엽니다.

## 고치기

맨 위의 `index.html`은 합쳐서 만든 파일이라 직접 고치지 않습니다. `source/`를 고친 뒤 `python3 source/build.py`를 실행합니다. **`source/`에는 정답과 결말이 그대로 들어 있습니다.**

| 파일 | 내용 |
|---|---|
| `source/data.js` | 튜닝 값(CONFIG), 사건 여섯 건, 엔딩, 출처 목록 |
| `source/sites.js` | 게임 속 웹사이트의 모양과 글 |
| `source/index.src.html` | 화면, 규칙, 소리 |
| `source/img/` | 게임에 들어가는 그림 |
| `source/tests/` | 자동 플레이(`play.py`), 답안 제출 시험(`persona.py`). Playwright 필요 |
| `source/art/` | 그림과 음악을 만든 스크립트. 기록용이며 원본 질감과 음원은 넣지 않아 그대로는 돌아가지 않음 |

주소 끝에 `#dev`를 붙이면 표지에 사건을 골라 시작하는 메뉴가 나옵니다. 고르면 저장된 진행이 지워집니다.

## 출처

| 쓴 곳 | 자료 | 만든 이 | 이용 조건 |
|---|---|---|---|
| 감정실, 달빛잡화점 | [Background Drones Vol 2](https://opengameart.org/content/background-drones-vol-2) (apartment, streets) | Tsorthan Grove | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| 두 엔딩 | [Ominous Ambiences](https://ppeak.itch.io/ambiences-free) (kind reminiscence, the darkness weeps) | Music by Preston Peak | [제작자 페이지의 이용 조건](https://ppeak.itch.io/ambiences-free). 음악 파일만 따로 재배포할 수 없음 |
| 보드와 검색 | [Unsolved Investigation](https://opengameart.org/content/unsolved-investigation) | isaiah658 | CC0 |
| 낙원빌라 | [Insistent](https://opengameart.org/content/insistent-background-loop) | yd | CC0 |
| 골무 사진 | U.S. National Park Service | | 퍼블릭 도메인 |

음악은 음량과 음색을 고치고 끊김 없이 이어지도록 잘라 썼습니다. 효과음은 코드로 만들었습니다. 글꼴은 Google Fonts에서 불러옵니다.
